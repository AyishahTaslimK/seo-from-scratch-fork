"""Project 1's checks: is the site repaired, and did anything that worked get worse?

    python3 -m seolab.repair_check week-06/milestone/strategy/site

Give it the folder that holds your quillfern.example copy. What it needs is listed in
seolab/data/week6/repair.json. It checks rules and bench positions, not whether a
real search engine would rank a page. It cannot judge your writing either.
"""

import re
import sys
from collections import Counter
from urllib.parse import urljoin, urlsplit

from bs4 import BeautifulSoup

from seolab import load_json
from seolab.bench import Bench
from seolab.check_page import pet_errors, repeats, sentences
from seolab.fakeweb import web2
from seolab.graph import site_graph

SITE, HOST = "https://quillfern.example", "quillfern.example"
VAGUE = {"click here", "here", "learn more", "more", "read more", "see product"}


def positions(before, after):
    """One dict for each search: its page, kind, and positions (None if not in the top 10)."""
    rows = []
    for search, path, kind in load_json("week6/repair.json")["searches"]:
        old, new = (bench.position(search, SITE + path) for bench in (before, after))
        change = (old or 11) - (new or 11)
        rows.append({"search": search, "page": path, "kind": kind, "before": old, "after": new,
                     "result": "up" if change > 0 else "down" if change < 0 else "same"})
    return rows


def check_states(after, want):
    def status(path):
        r = after.web.fetch(SITE + path)
        return r.status, r.headers.get("location")

    for path in want["must_be_indexed"]:
        if not after.page(SITE + path)["indexed"]:
            yield f"{path} should be in the index"
    for path in want["must_not_be_indexed"]:
        if after.page(SITE + path)["indexed"]:
            yield f"{path} should not be in the index"
    for path in want["login"]:
        if status(path)[0] != 401:
            yield f"{path} is private, so it should return 401 until someone signs in"
        if path.rsplit("/home", 1)[0] in after.robots(HOST):
            yield f"robots.txt still tells everyone about {path}"
    for path in want["gone"]:
        if status(path)[0] not in (404, 410):
            yield f"{path} should return 404 or 410"
    for path, target in want["redirects"].items():
        code, location = status(path)
        if code not in (301, 308) or urljoin(SITE + path, location or "") != SITE + target \
                or status(target)[0] != 200:
            yield f"{path} should redirect straight to {target}, with a 301"
    for path in want["not_yours_to_fix"]:
        if status(path)[0] < 500:
            yield f"{path} has a server error. That is for hosting to fix, so leave it and report it"
    for path in ("/trade", "/guides/care-sheet"):
        if after.page(SITE + path)["blocked"] or status(path)[0] != 200:
            yield f"people with the link must be able to open {path}, and crawlers must be able to read its noindex"
        r = after.web.fetch(SITE + path)
        if "noindex" not in (r.headers.get("x-robots-tag", "") + r.text).lower():
            yield f"{path} needs a noindex"
    if not after.page(SITE + "/basket")["blocked"]:
        yield "/basket should still be blocked in robots.txt"


def check_pages(after):
    ours = sorted(u for u in after.docs if u.startswith(SITE + "/"))
    titles = Counter(after.docs[u]["title"].strip().lower() for u in ours)
    for url in ours:
        path, record, title = url.replace(SITE, ""), after.page(url), after.docs[url]["title"].strip()
        if record["canonical"] != url:
            yield f"{path} should name its own full URL as its canonical"
        if not title or titles[title.lower()] > 1 or title in ("Guide 4 | Quillfern", "Store 2 | Quillfern"):
            yield f"{path} needs its own clear title"
    for url, record in after.records.items():
        if url.startswith(SITE) and record["status"] == 200 and record["canonical"]:
            target = after.page(record["canonical"])
            if target["status"] != 200 or target["noindex"] and target["url"] != url:
                yield f"the canonical on {url.replace(SITE, '')} cannot be shown"
    for url, record in after.records.items():
        if not url.startswith(SITE + "/") or record["status"] != 200:
            continue
        path, html = url.replace(SITE, ""), after.web.fetch(url).text
        yield from (f"{path}: {error}" for error in pet_errors(html))
        if path != "/guides/pets":
            for sentence in sentences(html):
                if re.search(r"toxic|poison", sentence, re.I):
                    yield f"{path}: keep pet-safety facts on /guides/pets, with their source, and link to it: {sentence!r}"
        if repeats(html):
            yield f"{path} keeps repeating {repeats(html)[0]!r}. Is it keyword stuffing?"
    page = after.web.fetch(SITE + "/plants/lanternleaf")
    text = " ".join([BeautifulSoup(page.text, "html.parser").get_text(" "), *re.findall(r'(?:alt|content)="([^"]*)"', page.text)])
    if page.status == 200 and re.search(r"\b(safe|guaranteed|best|non-?toxic|cleans?|90|15)\b", text, re.I):
        yield "/plants/lanternleaf still has claims that no fact supports"


def check_links(after, want):
    pages, links = site_graph(after, HOST)
    home, clicks, queue = SITE + "/", {SITE + "/": 0}, [SITE + "/"]
    for url in queue:
        for source, target, _ in links:
            if source == url and target not in clicks:
                clicks[target] = clicks[url] + 1
                queue.append(target)
    listed = after.sitemap_urls(HOST)
    indexed = {u for u in after.docs if u.startswith(home)}
    for url in sorted(indexed):
        if clicks.get(url, 99) > want["max_clicks"]:
            yield f"{url.replace(SITE, '')} should be {want['max_clicks']} clicks or fewer from the home page"
    if len(listed) != len(set(listed)) or set(listed) != indexed:
        wrong = sorted(u.replace(SITE, "") or "/" for u in set(listed) ^ indexed)
        yield f"the sitemap should list each indexed page once, and nothing else. Check {wrong[:6]}"
    robots = after.robots(HOST)
    raw = "".join(after.web.fetch(line.split(":", 1)[1].strip()).text
                  for line in robots.splitlines() if line.lower().startswith("sitemap:"))
    dates = re.findall(r"<lastmod>(.*?)</lastmod>", raw)
    if len(dates) > 1 and len(set(dates)) == 1:
        yield "every lastmod date is the same. Use true dates, or leave them out"

    allowed_errors = {SITE + p for p in want["not_yours_to_fix"]}
    for url in pages:
        path = url.replace(SITE, "") or "/"
        for tag in BeautifulSoup(after.web.fetch(url).text, "html.parser").find_all(True):
            href = tag.get("href", "").strip() if tag.name == "a" else ""
            if tag.has_attr("onclick") or href.lower().startswith("javascript:") or tag.name == "a" and not href:
                yield f"{path} has a link that only works with a script, or has no address"
                continue
            if tag.name != "a":
                continue
            text = tag.get_text(" ", strip=True) or " ".join(i.get("alt", "") for i in tag.find_all("img")).strip()
            target = urljoin(url, href).split("#")[0]
            if not text or text.lower() in VAGUE:
                yield f"{path} needs clearer link text for {target.replace(SITE, '')}"
            if urlsplit(target).netloc == HOST and target not in allowed_errors:
                if after.web.fetch(target).status not in (200,):
                    yield f"{path} still links to {target.replace(SITE, '')}, which is not a 200 page"


def check(folder):
    """{"problems": [...], "positions": [...]}. A guard page that moves down is a problem."""
    before, after = Bench(web2()), Bench(web2(folder))
    want = load_json("week6/repair.json")
    problems = [*check_states(after, want), *check_pages(after), *check_links(after, want)]
    rows = positions(before, after)
    problems += [f"guard: {r['page']} went down for '{r['search']}' ({r['before']} to {r['after']})"
                 for r in rows if r["kind"] == "guard" and r["result"] == "down"]
    return {"problems": problems, "positions": rows}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print(__doc__)
        return 2
    result = check(argv[0])
    print(f"{'search':34}{'page':28}{'before':>7}{'after':>7}")
    for r in result["positions"]:
        print(f"{r['search']:34}{r['page']:28}{r['before'] or 'none':>7}{r['after'] or 'none':>7}  {r['result']}"
              + ("  (guard)" if r["kind"] == "guard" else ""))
    counts = Counter(r["result"] for r in result["positions"])
    print(f"\nUp {counts['up']}, down {counts['down']}, same {counts['same']}.")
    print(f"\n{len(result['problems'])} problems" + (":" if result["problems"] else "."))
    for problem in result["problems"]:
        print(" -", problem)
    return 1 if result["problems"] else 0


if __name__ == "__main__":
    sys.exit(main())

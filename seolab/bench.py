"""The bench: a small search engine you can read from top to bottom.

    from seolab.bench import Bench
    bench = Bench()
    bench.page("https://quillfern.example/plants")     what happened to one URL
    bench.search("monstera plant")                     the results page, best first

    python3 -m seolab.bench page https://quillfern.example/plants
    python3 -m seolab.bench search "monstera plant"
    python3 -m seolab.bench --web2 page URL            the web for weeks 4 to 6

It is NOT Google. It shows at which stage a page was lost, and why. A result here says
nothing about a real ranking. Each rule below is marked with where it comes from:

    [documented]  Google's public documentation describes it
    [paper]       it comes from published research
    [invented]    the course made it up so the bench could be small

CRAWL
  C1 [documented]  Pages are found through links and sitemaps. Here the crawl starts
                   at each site's home page and at the sitemap its robots.txt names.
  C2 [documented]  Only <a href="..."> counts as a link.
                   [invented] Real search engines may also try other kinds of link.
  C3 [documented]  A URL that robots.txt blocks is not fetched. (A real search engine
                   may still list a blocked URL without reading it. The bench never does.)
  C4 [documented]  A redirect is followed to its target, and the target is the page.
                   [invented] Any other status that is not 200 ends the URL's story.

INDEX
  I1 [documented]  "noindex" in a robots meta tag or an X-Robots-Tag header keeps a
                   page out.
  I2 [documented]  rel="canonical" names the preferred URL of a group of duplicates.
                   [invented] The bench always obeys it. Google treats it as a strong
                   signal that it may ignore.
  I3 [documented]  Pages with the same content are grouped, and one is kept.
                   [invented] "The same" means identical main text, and the shortest
                   URL is kept.
  I4 [invented]    A page with fewer than 12 words of main text (not counting its h1)
                   is left out. Google does exclude "soft 404" pages, but it publishes
                   no word count.

RANK   score = (R1 + R2 + R3 + R4) x R5
  R1 [invented]    each query word in the title               3.0 x the word's rarity
  R2 [invented]    each query word in a heading               2.0 x the word's rarity
  R3 [paper]       query words in the main text, with BM25's  1.0 x the word's rarity
                   levelling-off for repeated words           x 2.2 tf / (tf + 1.2)
  R4 [invented]    each query word in the text of a link      1.0 x the word's rarity
                   to the page from another page. (Google documents that link text
                   helps it understand a page, but gives no weight.)
  R5 [paper]       PageRank: 1 + 0.1 x log2(PageRank / average), never below 0.8.
                   PageRank is published; this way of mixing it in is invented.
  R6 [documented]  Normally at most two pages from one site.
                   [invented] The bench never makes an exception.

  Words: lower case, with a final "s" removed from words of four or more letters
  (but not from words ending in "ss"), and common words such as "for" and "to" ignored.
  Rarity is log(1 + pages / pages containing the word). All [invented] except rarity,
  whose idea is [paper].

SHOW   [documented] A title link often comes from the <title>. A snippet usually comes from
       page text, or from the meta description when that describes the page better.
       [invented] The bench always shows the title. It shows the description if it
       contains every query word; otherwise, it shows the first sentence of the main
       text that contains the most query words.

Sources, read 2026-11-30:
  https://developers.google.com/search/docs/fundamentals/how-search-works
  https://developers.google.com/search/docs/crawling-indexing/links-crawlable
  https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
  https://developers.google.com/search/docs/appearance/ranking-systems-guide
  https://developers.google.com/search/docs/appearance/title-link
  https://developers.google.com/search/docs/appearance/snippet
  https://research.google/pubs/the-anatomy-of-a-large-scale-hypertextual-web-search-engine/
"""

import math
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, deque
from dataclasses import dataclass, field
from urllib.parse import urldefrag, urljoin, urlsplit

from bs4 import BeautifulSoup

from seolab.fakeweb import FakeWeb, web2
from seolab.robots import allowed, deciding_rule

STOP = set("a an and are at be by can do does for from how i in is it my of on or should "
           "the to what when where which why with you your".split())
MIN_WORDS = 12
MAX_HOPS = 10


def words(text):
    out = []
    for w in re.findall(r"[a-z0-9]+", text.lower().replace("'s", "").replace("’s", "")):
        if w in STOP:
            continue
        out.append(w[:-1] if len(w) >= 4 and w.endswith("s") and not w.endswith("ss") else w)
    return out


@dataclass
class Result:
    position: int
    url: str
    title: str
    snippet: str
    score: float
    rules: dict = field(default_factory=dict)  # {"R1": points, ..., "R5": multiplier}


class Bench:
    def __init__(self, web=None, user_agent="Googlebot"):
        self.web = web or FakeWeb()
        self.user_agent = user_agent
        self.records = {}   # url -> what happened to it
        self.docs = {}      # indexed url -> its words, title and text
        self._robots = {}
        self._crawl()
        self._index()
        self._pagerank()

    # ------------------------------------------------------------------ crawl

    def robots(self, domain):
        if domain not in self._robots:
            r = self.web.fetch(f"https://{domain}/robots.txt", self.user_agent)
            self._robots[domain] = r.text if r.status == 200 else ""
        return self._robots[domain]

    def sitemap_urls(self, domain):
        """Every URL in the sitemaps that the site's robots.txt names, in order."""
        urls = []
        for line in self.robots(domain).splitlines():
            if line.lower().startswith("sitemap:"):
                r = self.web.fetch(line.split(":", 1)[1].strip(), self.user_agent)
                if r.status == 200:
                    urls += [e.text.strip() for e in ET.fromstring(r.text).iter() if e.tag.endswith("}loc")]
        return urls

    def _new_record(self, url):
        return {"url": url, "found_by": [], "robots_rule": None, "blocked": False,
                "status": None, "location": None, "hops": 0, "noindex": None,
                "canonical": None, "words": None, "duplicate_of": None, "indexed": False}

    def _find(self, url, how, queue):
        url = urldefrag(url)[0]
        if urlsplit(url).netloc not in self._sites:
            return
        if url not in self.records:
            self.records[url] = self._new_record(url)
            queue.append(url)
        if how not in self.records[url]["found_by"]:
            self.records[url]["found_by"].append(how)

    def _crawl(self):
        self._sites = set(self.web.domains())
        self._soup, self.links = {}, []  # links: (from url, to url, link text)
        queue = deque()
        for domain in sorted(self._sites):
            self._find(f"https://{domain}/", "home", queue)
        for domain in sorted(self._sites):
            for url in self.sitemap_urls(domain):
                self._find(url, "sitemap", queue)
            for path in self.web.server(domain).get("fetched", []):  # a copy made by seolab.live
                self._find(f"https://{domain}{path}", "copy", queue)
        while queue:
            url = queue.popleft()
            rec, parts = self.records[url], urlsplit(url)
            path = (parts.path or "/") + (f"?{parts.query}" if parts.query else "")
            rec["robots_rule"] = deciding_rule(self.robots(parts.netloc), self.user_agent, path)
            if not allowed(self.robots(parts.netloc), self.user_agent, path):
                rec["blocked"] = True
                continue
            r = self.web.fetch(url, self.user_agent)
            rec["status"] = r.status
            if 300 <= r.status < 400 and "location" in r.headers:
                rec["location"] = urljoin(url, r.headers["location"])
                self._find(rec["location"], "redirect", queue)
            elif r.status == 200:
                self._read(url, rec, r, queue)
        for rec in self.records.values():
            rec["hops"] = self._hops(rec)

    def _hops(self, rec):
        """How many redirects until a URL that does not redirect. -1 for a loop or too many."""
        hops = 0
        while rec and rec["location"]:
            hops += 1
            if hops > MAX_HOPS:
                return -1
            rec = self.records.get(urldefrag(rec["location"])[0])
        return hops

    def _read(self, url, rec, response, queue):
        soup = BeautifulSoup(response.text, "html.parser")
        self._soup[url] = soup
        meta = soup.find("meta", attrs={"name": "robots"})
        if meta and "noindex" in meta.get("content", "").lower():
            rec["noindex"] = "meta"
        elif "noindex" in response.headers.get("x-robots-tag", "").lower():
            rec["noindex"] = "header"
        tag = soup.find("link", rel="canonical")
        if tag and tag.get("href"):
            rec["canonical"] = urljoin(url, tag["href"])
        rec["words"] = len(self._text(soup).split())
        for a in soup.find_all("a", href=True):
            target = urldefrag(urljoin(url, a["href"]))[0]
            self.links.append((url, target, a.get_text(" ", strip=True)))
            self._find(target, "link", queue)

    @staticmethod
    def _text(soup):
        """The main text, without the h1."""
        main = soup.find("main") or soup.body or soup
        h1 = main.find("h1")
        text = main.get_text(" ", strip=True)
        return text.replace(h1.get_text(" ", strip=True), "", 1).strip() if h1 else text

    # ------------------------------------------------------------------ index

    def _index(self):
        kept = {}  # main text -> the URL kept for it
        # Shortest URL first, so that I3 keeps the shortest of each group.
        for url in sorted(self._soup, key=lambda u: (len(u), u)):
            rec, soup = self.records[url], self._soup[url]
            if rec["noindex"]:
                continue
            if rec["canonical"] and rec["canonical"] != url:
                rec["duplicate_of"] = rec["canonical"]
                continue
            text = self._text(soup)
            if rec["words"] < MIN_WORDS:
                continue
            if text in kept:
                rec["duplicate_of"] = kept[text]
                continue
            kept[text] = url
            rec["indexed"] = True
            desc = soup.find("meta", attrs={"name": "description"})
            main = soup.find("main") or soup
            self.docs[url] = {
                "title": soup.title.get_text(strip=True) if soup.title else "",
                "description": desc.get("content", "") if desc else "",
                "headings": " ".join(h.get_text(" ", strip=True) for h in main.find_all(["h1", "h2", "h3"])),
                "text": text,
                "paragraphs": [p.get_text(" ", strip=True) for p in main.find_all("p")],
                "anchors": set(),
            }
        for source, target, anchor in self.links:
            final = self._final(target)
            if final in self.docs and source != final:
                self.docs[final]["anchors"].update(words(anchor))
        self._terms = {u: {"R1": set(words(d["title"])), "R2": set(words(d["headings"])),
                           "R3": Counter(words(d["text"])), "R4": d["anchors"]}
                       for u, d in self.docs.items()}
        df = Counter()
        for t in self._terms.values():
            df.update(set().union(t["R1"], t["R2"], t["R3"], t["R4"]))
        self._rarity = {w: math.log(1 + len(self.docs) / n) for w, n in df.items()}

    def _final(self, url):
        """The URL that stands for this one after redirects and duplicates."""
        for _ in range(MAX_HOPS):
            rec = self.records.get(url)
            step = rec and (rec["location"] or rec["duplicate_of"])
            if not step or step == url:
                break
            url = urldefrag(step)[0]
        return url

    def _pagerank(self, damping=0.85, rounds=50):
        urls = sorted(self.docs)
        out = {u: set() for u in urls}
        for source, target, _ in self.links:
            final = self._final(target)
            if source in out and final in out and source != final:
                out[source].add(final)
        rank = {u: 1 / len(urls) for u in urls} if urls else {}
        for _ in range(rounds):
            spare = sum(rank[u] for u in urls if not out[u])
            new = {u: (1 - damping) / len(urls) + damping * spare / len(urls) for u in urls}
            for u in urls:
                for v in out[u]:
                    new[v] += damping * rank[u] / len(out[u])
            rank = new
        self.pagerank = rank

    # ------------------------------------------------------------------ rank and show

    def score(self, query, url):
        """(score, rules) for one indexed URL. (0.0, {}) if no query word matches."""
        terms, rules = self._terms[url], {"R1": 0.0, "R2": 0.0, "R3": 0.0, "R4": 0.0}
        for w in set(words(query)):
            rarity = self._rarity.get(w, 0.0)
            tf = terms["R3"][w]
            rules["R1"] += 3.0 * rarity * (w in terms["R1"])
            rules["R2"] += 2.0 * rarity * (w in terms["R2"])
            rules["R3"] += 1.0 * rarity * 2.2 * tf / (tf + 1.2)
            rules["R4"] += 1.0 * rarity * (w in terms["R4"])
        total = sum(rules.values())
        if not total:
            return 0.0, {}
        rules["R5"] = max(0.8, 1 + 0.1 * math.log2(self.pagerank[url] * len(self.docs)))
        return total * rules["R5"], rules

    def search(self, query, k=10, per_site=2):
        """The top k results. per_site=None turns R6 off."""
        scored = [(*self.score(query, url), url) for url in self.docs]
        scored = sorted((s for s in scored if s[0] > 0), key=lambda s: (-s[0], s[2]))
        results, seen = [], Counter()
        for score, rules, url in scored:
            site = urlsplit(url).netloc
            if per_site and seen[site] >= per_site:
                continue
            seen[site] += 1
            results.append(Result(len(results) + 1, url, self.docs[url]["title"],
                                  self._snippet(query, url), round(score, 2),
                                  {r: round(v, 2) for r, v in rules.items()}))
            if len(results) == k:
                break
        return results

    def _snippet(self, query, url):
        doc, wanted = self.docs[url], set(words(query))
        if doc["description"] and wanted <= set(words(doc["description"])):
            return doc["description"]
        sentences = [s for p in doc["paragraphs"] for s in re.split(r"(?<=[.?!])\s+", p) if s]
        return max(sentences, key=lambda s: len(wanted & set(words(s))), default="")

    def position(self, query, url, k=10):
        """This URL's position in the top k results, or None."""
        return next((r.position for r in self.search(query, k) if r.url == url), None)

    def page(self, url):
        """What happened to one URL: a dict of evidence. It does not name the stage."""
        return dict(self.records.get(url) or self._new_record(url))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    web = FakeWeb()
    if argv[:1] == ["--web2"]:
        argv, web = argv[1:], web2()
    if len(argv) != 2 or argv[0] not in ("page", "search"):
        print('usage: python3 -m seolab.bench [--web2] page URL\n'
              '       python3 -m seolab.bench [--web2] search "QUERY"')
        return 2
    bench = Bench(web)
    if argv[0] == "page":
        for key, value in bench.page(argv[1]).items():
            print(f"{key:13} {value}")
    else:
        for r in bench.search(argv[1]):
            print(f"{r.position:2}  {r.url}\n    {r.title}\n    {r.snippet}\n    score {r.score}  {r.rules}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

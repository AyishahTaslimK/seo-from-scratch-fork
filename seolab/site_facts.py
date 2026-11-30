"""Given - the facts about each URL on a site. It does not say what is wrong.

    python3 -m seolab.site_facts quillfern.example                     one line for each URL
    python3 -m seolab.site_facts quillfern.example --save facts.csv    the same, for a spreadsheet
    python3 -m seolab.site_facts quillfern.example --url /guides       one URL: its facts, the
                                                                       pages linking to it, its HTML

Without --folder, it reads the web for weeks 4 to 6. For another site, such as Project 2's,
add --folder and the folder that holds the site's folder.

"not fetched" means that nobody asked for the page, so nothing is known about it.
Titles are cut to 60 characters on the screen, but not in the CSV file.
"""

import argparse
import csv
import sys
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from seolab.bench import Bench
from seolab.fakeweb import FakeWeb, web2

FIELDS = ["url", "status", "goes_to", "robots_rule", "noindex", "canonical", "in_sitemap", "pages_linking", "title"]


def linking_pages(bench, site):
    """{url: the other pages on this site that link straight to it}. Redirects are not followed."""
    found = {}
    for source, target, _ in bench.links:
        if source.startswith(f"https://{site}/") and source != target:
            found.setdefault(target, set()).add(source)
    return found


def facts(bench, site):
    listed, linking, rows = set(bench.sitemap_urls(site)), linking_pages(bench, site), []
    for url in sorted(u for u in bench.records if u.startswith(f"https://{site}/")):
        page = bench.page(url)
        soup = BeautifulSoup(bench.web.fetch(url).text if page["status"] == 200 else "", "html.parser")
        status = "blocked" if page["blocked"] else page["status"] or "not fetched"
        rows.append({
            "url": url, "status": status, "goes_to": page["location"] or "",
            "robots_rule": page["robots_rule"] or "", "noindex": page["noindex"] or "",
            "canonical": page["canonical"] if page["canonical"] not in (None, url) else "",
            "in_sitemap": "yes" if url in listed else "no", "pages_linking": len(linking.get(url, ())),
            "title": soup.title.get_text(" ", strip=True) if soup.title else "",
        })
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("site")
    parser.add_argument("--folder")
    parser.add_argument("--save")
    parser.add_argument("--url")
    args = parser.parse_args(argv)
    bench = Bench(FakeWeb(args.folder) if args.folder else web2())
    rows = facts(bench, args.site)
    if not rows:
        print(f"There is no site called {args.site} in that folder.")
        return 1
    if args.url:
        url = urljoin(f"https://{args.site}/", args.url)
        row = next((r for r in rows if r["url"] == url), None)
        if row is None:
            print(f"A crawler did not find {url}.")
            return 1
        for name in FIELDS:
            print(f"{name:14} {row[name]}")
        print("\nPages linking to it:")
        print("\n".join(sorted(linking_pages(bench, args.site).get(url, {"none"}))))
        if row["status"] == 200:
            print("\n" + bench.web.fetch(url).text)
        return 0
    if args.save:
        with open(args.save, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, FIELDS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        print(f"Saved {len(rows)} URLs to {args.save}")
        return 0
    for row in rows:
        notes = [f"goes to {row['goes_to']}" if row["goes_to"] else "", row["robots_rule"],
                 f"noindex in the {row['noindex']}" if row["noindex"] else "",
                 f"canonical {row['canonical']}" if row["canonical"] else "",
                 "in the sitemap" if row["in_sitemap"] == "yes" else "", f"{row['pages_linking']} pages link here",
                 repr(row["title"][:60]) if row["title"] else ""]
        print(f"{row['status']!s:12} {row['url']}\n{'':12} {' | '.join(n for n in notes if n)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

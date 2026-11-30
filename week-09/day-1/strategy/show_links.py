"""Given - look at the invented links to Quillfern.

    python3 show_links.py                         each site, with what a person found
    python3 show_links.py windowsillweekly        that site's links (the first 10)
    python3 show_links.py watering-chart          links to that page (the first 10)
"""

import sys
from collections import Counter
from urllib.parse import urlsplit

from seolab import load_csv


def name(host):
    return ".".join(host.lower().split(".")[-2:])


if __name__ == "__main__":
    links = {(r["source"].lower().split("#")[0], r["target"], r["anchor"]): r for r in load_csv("week9/backlinks.csv")}
    if len(sys.argv) == 1:
        counts = Counter(name(urlsplit(r["source"]).netloc) for r in links.values())
        for s in load_csv("week9/sites.csv"):
            print(f"{counts[name(s['site'])]:>4} links  {name(s['site']):26} {s['topic']:26} {s['note']}")
    else:
        found = [r for r in links.values()
                 if sys.argv[1] in name(urlsplit(r["source"]).netloc) or sys.argv[1] in r["target"]]
        for r in found[:10]:
            print(f"{r['source']}\n    to {r['target']}\n    text {r['anchor']!r}, rel {r['rel']!r}, "
                  f"first seen {r['first_seen']}, {r['status']}")
        print(f"{len(found)} links")

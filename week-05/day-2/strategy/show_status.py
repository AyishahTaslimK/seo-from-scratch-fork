"""Given - show each step from a URL to its last page, with that page's title.

    python3 show_status.py /spring-sale
"""

import sys
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from seolab.fakeweb import web2

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    web, url = web2(), urljoin("https://quillfern.example/", sys.argv[1])
    for _ in range(6):
        r = web.fetch(url)
        print(r.status, url)
        if "location" not in r.headers:
            soup = BeautifulSoup(r.text, "html.parser")
            print("title:", soup.title.get_text() if soup.title else "none")
            print("text: ", (soup.main or soup).get_text(" ", strip=True)[:120])
            break
        url = urljoin(url, r.headers["location"])
    else:
        print("Stopped after 6 requests.")

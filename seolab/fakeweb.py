"""An offline web. Every lab and every test fetches through this, never the network.

    from seolab.fakeweb import FakeWeb
    r = FakeWeb().fetch("https://quillfern.example/plants")
    r.status, r.headers, r.text

A site is a folder: seolab/web/<domain>/. It holds the files the site serves
(index.html, plants.html, plants/monstera.html, robots.txt, sitemap.xml) and
_server.json, which says how its server behaves:

    "redirects":  {"/old": [301, "/new"]}                  status and Location header
    "status":     {"/gone": 410}                           an error instead of a page
    "headers":    {"/page": {"x-robots-tag": "noindex"}}   extra response headers
    "fetched":    ["/", "/page"]                           a copy of part of a real site, made
                                                           by seolab.live. Any other page has
                                                           status 0: nobody fetched it

Weeks 4 to 6 use web2(): the same web with more pages and more faults on top. It is kept
in seolab/web2/, and weeks 1 to 3 never read it. You can put your own edited files on top
as well. The first folder that has a file wins, and that includes _server.json:

    from seolab.fakeweb import web2
    web2("my_site")        my_site/quillfern.example/guides/watering.html, and so on

fetch() never follows a redirect. A query string ("?sort=price") does not change which
file is served, which is how one page comes to live at many URLs on real sites too.
"""

import json
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

WEB_ROOT = Path(__file__).parent / "web"


@dataclass
class Response:
    url: str
    status: int
    headers: dict = field(default_factory=dict)
    text: str = ""


class FakeWeb:
    def __init__(self, *roots):
        """roots: folders of sites. The first one that has a file wins."""
        self.roots = [Path(r).resolve() for r in roots or (WEB_ROOT,)]

    def domains(self):
        return sorted({p.name for root in self.roots for p in root.iterdir() if p.is_dir()})

    def _file(self, domain, name):
        """The file a site would serve, or None. A name can never lead outside the site."""
        for root in self.roots:
            path = (root / domain / name).resolve()
            if path.is_relative_to(root / domain) and path.is_file():
                return path
        return None

    def server(self, domain):
        path = self._file(domain, "_server.json")
        return json.loads(path.read_text(encoding="utf-8")) if path else {}

    def files(self, domain):
        """The URL of every HTML file a site has, whether or not anything links to it.
        A search engine never gets this list; only a site's owner does."""
        urls = set()
        for root in self.roots:
            for path in (root / domain).rglob("*.html"):
                rel = path.relative_to(root / domain).with_suffix("").as_posix()
                urls.add(f"https://{domain}/" + ("" if rel == "index" else rel))
        return sorted(urls)

    def fetch(self, url, user_agent="Googlebot"):
        parts = urlsplit(url)
        domain, path = parts.netloc.lower(), parts.path or "/"
        if domain not in self.domains():
            return Response(url, 0)  # no such site: nothing answered
        server = self.server(domain)
        headers = {k.lower(): v for k, v in server.get("headers", {}).get(path, {}).items()}
        if path in server.get("redirects", {}):
            status, target = server["redirects"][path]
            return Response(url, status, {**headers, "location": target})
        if path in server.get("status", {}):
            return Response(url, server["status"][path], headers)
        name = path.strip("/") or "index"
        file = self._file(domain, name if "." in name.rsplit("/", 1)[-1] else name + ".html")
        if file is None or file.name == "_server.json":
            return Response(url, 0 if "fetched" in server else 404, headers)
        return Response(url, 200, headers, file.read_text(encoding="utf-8"))


def web2(*overlays):
    """The web for weeks 4 to 6, with any folders of your own files on top."""
    return FakeWeb(*overlays, WEB_ROOT.parent / "web2", WEB_ROOT)

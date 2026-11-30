"""A site's own pages and the links between them, from a bench.

    from seolab.graph import site_graph
    pages, links = site_graph(bench, "quillfern.example")

pages   every URL that a crawler can fetch with status 200, found or listed, in order.
        A page that the bench does not index is still here, because people use it.
links   (from, to, link text) between two of those pages. A link to a redirect leads to
        its last page. Links to errors, to blocked pages and from a page to itself are
        left out. Query strings make separate URLs, so sorted lists are left out too.
"""

from urllib.parse import urldefrag, urlsplit


def site_graph(bench, site):
    home = f"https://{site}/"
    pages = sorted(u for u, r in bench.records.items()
                   if u.startswith(home) and r["status"] == 200 and not urlsplit(u).query)
    known, links = set(pages), []
    for source, target, text in bench.links:
        for _ in range(10):
            record = bench.records.get(target)
            if not record or not record["location"]:
                break
            target = urldefrag(record["location"])[0]
        if source in known and target in known and source != target:
            links.append((source, target, text))
    return pages, links

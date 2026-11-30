from collections import Counter

import pytest

from seolab.fakeweb import Response

Q = "https://quillfern.example"
T = "https://t.example"


def page(canonical=None, h1="Pots", extra=""):
    link = f'<link rel="canonical" href="{canonical}">' if canonical else ""
    return 200, f"{link}{extra}<h1>{h1}</h1>"


class Web:
    def __init__(self, pages):
        self.pages = pages

    def fetch(self, url):
        status, text = self.pages.get(url.replace(T, ""), (404, ""))
        return Response(url, status, {"location": text} if 300 <= status < 400 else {}, text)


def canonicals(load):
    load("directives.py")
    return load("canonicals.py")


def test_declared_and_h1(load):
    m = canonicals(load)
    assert m.declared('<link rel="canonical" href="/b">', T + "/a") == T + "/b"
    assert m.declared('<link rel="canonical" href="">', T + "/a") is None
    assert (m.first_h1("<h1> Clay Pots </h1><h1>x</h1>"), m.first_h1("")) == ("clay pots", "")


@pytest.mark.parametrize("pages,want", [
    ({"/a": page()}, "no canonical"),
    ({"/a": page("/a")}, None),
    ({"/a": page("/private/b"), "/private/b": page()}, "target is blocked"),
    ({"/a": page("/b"), "/b": (301, "/c")}, "target redirects"),
    ({"/a": page("/b")}, "target has status 404"),
    ({"/a": page("/b"), "/b": page("/b", extra='<meta name="robots" content="noindex">')}, "target is noindex"),
    ({"/a": page("/b"), "/b": page("/c")}, "target has a different canonical"),
    ({"/a": page("/b", "Fig"), "/b": page("/b", "Rubber plant")}, "target may be a different page"),
    ({"/a": page("/b"), "/b": page("/b")}, None),
    ({"/a": page("/b"), "/b": page()}, None),
])
def test_problem(load, pages, want):
    assert canonicals(load).problem(Web(pages), "User-agent: *\nDisallow: /private/", T + "/a") == want


def test_finding_eight_of_ten_canonicals_to_another_url_are_wrong(load, bench2):
    m, robots = canonicals(load), bench2.robots("quillfern.example")
    urls = [u for u, r in bench2.records.items() if u.startswith(Q) and r["status"] == 200]
    found = {u.replace(Q, ""): m.problem(bench2.web, robots, u) for u in urls}
    assert (len(found), Counter(found.values())) == (59, {
        None: 45, "no canonical": 6, "target may be a different page": 4, "target redirects": 1,
        "target is noindex": 1, "target has a different canonical": 1, "target has status 404": 1})
    elsewhere = {u for u in urls if m.declared(bench2.web.fetch(u).text, u) not in (None, u)}
    good = sorted(u.replace(Q, "") for u in elsewhere if found[u.replace(Q, "")] is None)
    assert len(elsewhere) == 10 and good == ["/plants?sort=name", "/plants?sort=price"], \
        "only the two sorted lists are real copies of the page that they name"
    assert found["/plants/monstera-large"] == "target is noindex", "so neither version can be shown"

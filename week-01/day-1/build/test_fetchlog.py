from collections import Counter

from seolab.fakeweb import FakeWeb, Response

Q = "https://quillfern.example"


class Chain:
    """A web where /0 redirects to /1, /1 to /2, and so on, until /n, which is a page."""

    def __init__(self, n):
        self.n = n

    def fetch(self, url):
        i = int(url.rsplit("/", 1)[1])
        return Response(url, 301, {"location": f"/{i + 1}"}) if i < self.n else Response(url, 200)


class TestFollow:
    def test_a_page(self, load):
        assert load("fetchlog.py").follow(FakeWeb(), Q + "/plants") == {
            "hops": [(Q + "/plants", 200)], "final": Q + "/plants", "problem": None}

    def test_a_chain_lists_every_hop(self, load):
        r = load("fetchlog.py").follow(FakeWeb(), Q + "/spring-sale")
        assert r["hops"] == [(Q + "/spring-sale", 302), (Q + "/sale", 301), (Q + "/offers", 301), (Q + "/plants", 200)], \
            "three redirects, then the page - and the statuses are not all the same"
        assert r["final"] == Q + "/plants"

    def test_a_loop_stops(self, load):
        r = load("fetchlog.py").follow(FakeWeb(), Q + "/winter-sale")
        assert r == {"hops": [(Q + "/winter-sale", 302), (Q + "/winter-offers", 302)], "final": None, "problem": "loop"}

    def test_ten_redirects_are_allowed(self, load):
        r = load("fetchlog.py").follow(Chain(10), "https://x.example/0")
        assert r["problem"] is None and r["final"] == "https://x.example/10" and len(r["hops"]) == 11

    def test_eleven_are_not(self, load):
        r = load("fetchlog.py").follow(Chain(11), "https://x.example/0")
        assert r["problem"] == "too many" and r["final"] is None and len(r["hops"]) == 11


def test_labels(load):
    m = load("fetchlog.py")
    web = FakeWeb()
    got = [m.label(m.follow(web, Q + p)) for p in ("/", "/spring-sale", "/winter-sale", "/plants/calathea")]
    assert got == ["ok", "redirect", "loop", "error"]


def test_finding_five_of_41_links_do_not_lead_straight_to_a_page(load, bench):
    m = load("fetchlog.py")
    targets = {to for source, to, _ in bench.links if source.startswith(Q) and to.startswith(Q)}
    counts = Counter(m.label(m.follow(bench.web, url)) for url in targets)
    assert counts == {"ok": 36, "error": 3, "redirect": 1, "loop": 1}, \
        "Quillfern links to 41 of its own URLs: 3 are errors, 1 is a chain and 1 never ends"

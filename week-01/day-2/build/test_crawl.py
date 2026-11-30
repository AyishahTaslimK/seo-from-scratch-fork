from collections import Counter

from seolab.fakeweb import FakeWeb, Response

Q = "https://quillfern.example"


class Tiny:
    """/ links to /b and /a. The short way to /d is through /b, the long way through /a and /c.
    The link to /b comes first on purpose: a depth-first crawl then takes the long way."""
    pages = {
        "/robots.txt": "User-agent: *\nDisallow: /*?sort=",
        "/": '<a href="/b#part">b</a><a href="/a">a</a><a href="https://other.example/">x</a>'
             '<a href="/a?sort=price">sort</a>',
        "/a": '<a href="c">c</a>', "/c": '<a href="/d">d</a>', "/b": '<a href="/d">d</a>', "/d": "",
    }

    def fetch(self, url):
        path = url.replace("https://t.example", "")
        return Response(url, 200, {}, self.pages[path]) if path in self.pages else Response(url, 404)


class TestLinks:
    def test_full_urls_once_without_fragments(self, load):
        html = '<a href="/b#x">1</a><a href="c">2</a><a href="/b">3</a><a>no href</a>'
        assert load("crawl.py").links(html, "https://t.example/a/") == ["https://t.example/b", "https://t.example/a/c"]

    def test_a_script_is_not_a_link(self, load):
        html = "<span onclick=\"location.href='/hidden'\">go</span><a href='/seen'>go</a>"
        assert load("crawl.py").links(html, "https://t.example/") == ["https://t.example/seen"], \
            "search engines are only sure to follow <a href>"


class TestCrawl:
    def test_stays_on_the_site_and_counts_the_fewest_clicks(self, load):
        pages = load("crawl.py").crawl(Tiny(), "https://t.example/")
        assert {u.replace("https://t.example", ""): p["depth"] for u, p in pages.items()} == \
            {"/": 0, "/a": 1, "/b": 1, "/a?sort=price": 1, "/c": 2, "/d": 2}, \
            "/d is two clicks away through /b, not three through /a and /c"

    def test_robots_sees_the_query_string(self, load):
        pages = load("crawl.py").crawl(Tiny(), "https://t.example/")
        assert pages["https://t.example/a?sort=price"]["status"] is None, "the rule is Disallow: /*?sort="
        assert pages["https://t.example/a"]["status"] == 200

    def test_limit(self, load):
        assert len(load("crawl.py").crawl(Tiny(), "https://t.example/", limit=2)) == 2

    def test_blocked_urls_are_recorded_but_not_fetched(self, load):
        pages = load("crawl.py").crawl(FakeWeb(), Q + "/")
        assert pages[Q + "/guides/repotting"]["status"] is None

    def test_redirect_targets_are_followed(self, load):
        pages = load("crawl.py").crawl(FakeWeb(), Q + "/")
        assert pages[Q + "/spring-sale"] == {"depth": 1, "status": 302}
        assert pages[Q + "/offers"] == {"depth": 3, "status": 301}


def test_finding_links_miss_four_of_the_37_pages(load):
    web = FakeWeb()
    pages = load("crawl.py").crawl(web, Q + "/")
    assert len(pages) == 44, "44 URLs found, more than the 37 page files: sorted copies, redirects and errors are URLs too"
    assert Counter(p["status"] for p in pages.values()) == {200: 33, 302: 3, None: 3, 301: 2, 404: 1, 410: 1, 503: 1}
    missed = [u.replace(Q, "") for u in web.files("quillfern.example") if u not in pages]
    assert missed == ["/guides/humidity", "/guides/winter-care", "/pots/self-watering", "/trade"], \
        "no link on Quillfern's own site reaches these four"

from collections import Counter

from seolab.graph import site_graph

HOME = "https://quillfern.example/"
# /b comes before /a, so that a depth-first search takes the long way to /d
LINKS = [("/", "/b", "B"), ("/", "/a", "A"), ("/a", "/c", "C"), ("/c", "/d", "D"), ("/b", "/d", "D"),
         ("/x", "/y", "Y"), ("/y", "/x", "X"), ("/z", "/z", "Z")]
PAGES = ["/", "/a", "/b", "/c", "/d", "/x", "/y", "/z"]


def test_fewest_clicks(load):
    assert load("depth.py").depths(LINKS, "/") == {"/": 0, "/b": 1, "/a": 1, "/c": 2, "/d": 2}


def test_links_may_have_only_two_parts(load):
    assert load("depth.py").depths([("/", "/a")], "/") == {"/": 0, "/a": 1}


def test_an_orphan_has_no_link_from_another_page(load):
    assert load("depth.py").orphans(PAGES, LINKS, "/") == ["/z"], "a link from a page to itself does not count"


def test_unreachable_includes_closed_groups(load):
    assert load("depth.py").unreachable(PAGES, LINKS, "/") == ["/x", "/y", "/z"]


def test_deep_pages(load):
    links = [("/", "/a"), ("/a", "/c"), ("/a", "/b"), ("/b", "/d")]
    assert load("depth.py").deep_pages(["/d", "/c", "/b", "/a", "/", "/z"], links, "/", limit=1) == [
        ("/d", 3), ("/b", 2), ("/c", 2)]


def test_finding_products_are_four_clicks_away(load, bench2):
    m = load("depth.py")
    pages, links = site_graph(bench2, "quillfern.example")
    short = lambda url: url.replace("https://quillfern.example", "")
    assert Counter(m.depths(links, HOME).values()) == {0: 1, 1: 10, 2: 37, 3: 3, 4: 2}
    assert [(short(p), n) for p, n in m.deep_pages(pages, links, HOME)] == [
        ("/plants/lanternleaf", 4), ("/plants/moss-pole", 4), ("/plants/cast-iron-plant", 3),
        ("/plants/page-3", 3), ("/plants/parlour-palm", 3)], "'More plants' hides every product behind it"
    assert [short(p) for p in m.orphans(pages, links, HOME)] == [
        "/guides/humidity", "/plants/monstera-xl", "/plants/pothos-set"], \
        "one needs a link. The other two should be redirects, so they do not"

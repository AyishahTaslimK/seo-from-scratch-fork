import pytest

from seolab import load_csv


def row(source, target="https://q.example", anchor="Pots", rel=""):
    return {"source": source, "target": target, "anchor": anchor, "rel": rel}


@pytest.mark.parametrize("url,want", [("https://WWW.Shop.example:443/a", "shop.example"),
                                      ("http://shop.example", "shop.example"), ("https://a.b.shop.example/", "shop.example")])
def test_site(load, url, want):
    assert load("backlinks.py").site(url) == want


def test_clean_url(load):
    clean = load("backlinks.py").clean_url
    assert clean("HTTPS://Q.Example#top") == "https://q.example/"
    assert clean("https://q.example/Page?A=1#x") == "https://q.example/Page?A=1", "a path's capitals can matter"


def test_unique_keeps_the_first(load):
    rows = [row("https://A.example/x#1"), row("https://a.example/x", "https://Q.example/", " pots "),
            row("https://a.example/x", anchor="Other")]
    assert load("backlinks.py").unique(rows) == [rows[0], rows[2]]


@pytest.mark.parametrize("rel,want", [("", True), ("noopener", True), ("NoFollow", False), ("ugc,nofollow", False),
                                      ("noopener sponsored", False), ("UGC", False)])
def test_followed(load, rel, want):
    assert load("backlinks.py").followed(rel) is want


def test_by_site(load):
    rows = [row("https://z.example/1"), row("https://www.b.example/1", rel="ugc"), row("https://b.example/2"),
            row("https://b.example/2#again"), row("https://a.example/1", "https://q.example/p")]
    got = load("backlinks.py").by_site(rows)
    assert list(got) == ["b.example", "a.example", "z.example"]
    assert got["b.example"] == {"links": 2, "followed": 1, "targets": {"https://q.example/"}}


def test_finding_one_site_has_most_of_the_links(load):
    m, rows = load("backlinks.py"), load_csv("week9/backlinks.csv")
    sites = m.by_site(rows)
    assert (len(rows), len(m.unique(rows)), len(sites)) == (213, 212, 19)
    assert list(sites.items())[0][0] == "plantpartners.example" and sites["plantpartners.example"]["links"] == 180, \
        "85% of the links come from one site. 212 links sounds like a lot, and 19 sites does not"
    assert sites["rootboundforum.example"]["followed"] == 0, "its links are all marked as user content"
    assert sum(s["followed"] > 0 for s in sites.values()) == 17

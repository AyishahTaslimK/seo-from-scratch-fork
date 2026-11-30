import pytest

Q = "https://quillfern.example"
XML = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc> https://t.example/b </loc><lastmod>2026-11-01</lastmod></url>
  <url><loc>https://t.example/a</loc></url>
</urlset>"""
GOOD = {"blocked": False, "location": None, "status": 200, "noindex": None, "duplicate_of": None, "indexed": True}


def test_read(load):
    assert load("sitemaps.py").read_sitemap(XML) == [("https://t.example/b", "2026-11-01"), ("https://t.example/a", None)]


@pytest.mark.parametrize("change,want", [
    ({}, None),
    ({"blocked": True, "status": None, "indexed": False}, "blocked"),
    ({"location": "/x", "status": 301, "indexed": False}, "redirect"),
    ({"status": 404, "indexed": False}, "error"),
    ({"noindex": "header", "duplicate_of": "/y", "indexed": False}, "noindex"),
    ({"duplicate_of": "/y", "indexed": False}, "duplicate"),
    ({"indexed": False}, "too little text"),
])
def test_reason(load, change, want):
    assert load("sitemaps.py").reason({**GOOD, **change}) == want


def test_compare(load):
    pages = {"/c": GOOD, "/a": GOOD, "/b": {**GOOD, "noindex": "meta", "indexed": False},
             "/d": {**GOOD, "status": 404, "indexed": False}}
    entries = [("/z", None), ("/b", None), ("/b", None), ("/a", None)]
    assert load("sitemaps.py").compare(entries, pages) == {
        "remove": [("/b", "noindex"), ("/z", "not found")], "add": ["/c"]}


def test_lastmod_pattern(load):
    pattern = load("sitemaps.py").lastmod_pattern
    assert pattern([("a", None)]) == "none"
    assert pattern([("a", "2026-11-29"), ("b", "2026-11-29"), ("c", None)]) == "all the same"
    assert pattern([("a", "2026-11-29")]) == "varied", "one date is not a pattern"
    assert pattern([("a", "2026-11-29"), ("b", "2026-11-28")]) == "varied"


def test_finding_nine_entries_should_go_and_nineteen_pages_are_missing(load, bench2):
    m = load("sitemaps.py")
    entries = m.read_sitemap(bench2.web.fetch(Q + "/sitemap.xml").text)
    got = m.compare(entries, {u: r for u, r in bench2.records.items() if u.startswith(Q)})
    assert (len(entries), m.lastmod_pattern(entries)) == (32, "all the same"), "every page 'changed' on one day"
    assert [(u.replace(Q, ""), why) for u, why in got["remove"]] == [
        ("/guides/repotting", "blocked"), ("/plants/boston-fern", "error"), ("/plants/fiddle-leaf-fig", "duplicate"),
        ("/plants/monstera-xl", "noindex"), ("/plants/peace-lily", "noindex"), ("/plants/pothos-set", "duplicate"),
        ("/plants/zz-plant", "noindex"), ("/sale", "redirect"), ("/wholesale", "blocked")]
    assert len(got["add"]) == 19
    assert Q + "/plants/orchid" in [u for u, _ in entries] and Q + "/plants/orchid" not in dict(got["remove"]), \
        "the soft 404 gets through, so use Tuesday's check too. And fix the peace lily: do not just delist it"

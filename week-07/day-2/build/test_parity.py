import json

from seolab.recorded import PAGES, load as recorded

Q = "https://quillfern.example"
U = "https://t.example/a"


def ld(value):
    return f'<script type="application/ld+json">{json.dumps(value)}</script>'


class TestTypes:
    def test_every_shape(self, load):
        html = ld({"@type": "Product", "offers": {"@type": "Offer"}}) + ld([{"@type": ["Store", "GardenStore"]}]) + \
            ld({"@graph": [{"@type": "WebPage"}, {"@type": "BreadcrumbList"}]})
        assert load("parity.py").types(html) == {"Product", "Store", "GardenStore", "WebPage", "BreadcrumbList"}, \
            "the Offer is part of the product, so it does not count"

    def test_invalid_json_is_not_hidden(self, load):
        assert load("parity.py").types('<script type="application/ld+json">{oops</script>') == {"invalid JSON"}
        assert load("parity.py").types("<script>var x = 1</script>") == set()


def test_read(load):
    html = "<title>T</title><nav><a href='/x'>x</a></nav><main><h1>A</h1><h4>no</h4><p>b</p><a href='c'>c</a></main>"
    assert load("parity.py").read(html, U) == {
        "title": {"T"}, "headings": {"A"}, "paragraphs": {"b"}, "links": {"https://t.example/c"}, "types": set()}
    assert load("parity.py").read("<p>b</p>", U)["title"] == set()


def test_only_what_the_phone_lacks(load):
    mobile, desktop = "<title>T</title><p>one</p><p>phone</p>", "<title>T</title><p>one</p><p>two</p><h2>B</h2><h2>A</h2>"
    assert load("parity.py").missing_on_mobile(mobile, desktop, U) == {"headings": ["A", "B"], "paragraphs": ["two"]}
    assert load("parity.py").missing_on_mobile(desktop, desktop, U) == {}


def test_closed_sections_are_not_missing(load):
    mobile = "<main><details><summary><h2>Winter</h2></summary><p>Less water.</p></details></main>"
    assert load("parity.py").missing_on_mobile(mobile, "<main><h2>Winter</h2><p>Less water.</p></main>", U) == {}


def test_finding_three_of_eight_phone_pages_lose_something(load):
    m = load("parity.py")
    found = {p: m.missing_on_mobile(recorded(p, "mobile"), recorded(p, "desktop"), Q + p) for p in PAGES}
    assert {p: sorted(f) for p, f in found.items() if f} == {
        "/plants": ["links"], "/plants/monstera": ["types"], "/shops/leeds": ["headings", "links", "paragraphs"]}
    assert len(found["/plants"]["links"]) == 4, "four plants only appear after a tap on 'Show more'"
    assert found["/plants/monstera"] == {"types": ["Product"]}
    assert found["/guides/watering"] == {}, "its sections are closed on a phone, but they are all in the HTML"

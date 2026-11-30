import json

import pytest

from seolab import DATA

OFFER = {"@type": "Offer", "price": 42, "priceCurrency": "GBP"}
PRODUCT = {"@type": "Product", "name": "Fern", "image": "x.jpg", "offers": OFFER}


def ld(value):
    return f'<script type="application/ld+json">{json.dumps(value)}</script>'


class TestNodes:
    def test_every_shape(self, load):
        html = ld({"a": 1}) + ld([{"b": 2}, {"c": 3}]) + ld({"@graph": [{"d": 4}]}) + \
            '<script type="application/ld+json">{oops,}</script>' + ld({"e": 5})
        assert load("richdata.py").nodes(html) == ([{"a": 1}, {"b": 2}, {"c": 3}, {"d": 4}, {"e": 5}], 1)

    def test_valid_json_that_is_not_an_object_is_ignored(self, load):
        html = ld("text") + ld([1, {"a": 1}, None]) + ld(None) + ld({"@graph": ["x", {"b": 2}]})
        assert load("richdata.py").nodes(html) == ([{"a": 1}, {"b": 2}], 0)

    def test_as_list(self, load):
        assert [load("richdata.py").as_list(v) for v in (None, [1], "x")] == [[], [1], ["x"]]


@pytest.mark.parametrize("change,want", [
    ({}, []),
    ({"name": ""}, ["product: no name"]),
    ({"image": None, "offers": None}, ["product: no image", "product: no offers"]),
    ({"offers": {"price": 0}}, ["product: no price above zero", "product: no priceCurrency"]),
    ({"offers": {"price": "ask us", "priceCurrency": "GBP"}}, ["product: no price above zero"]),
    ({"offers": {"price": "42.00", "priceCurrency": "GBP"}}, []),
    ({"offers": [OFFER, {"price": 5}]}, ["product: no priceCurrency"]),
])
def test_product(load, change, want):
    assert load("richdata.py").product_problems({**PRODUCT, **change}) == want


def test_breadcrumb(load):
    check = load("richdata.py").breadcrumb_problems
    step = lambda n, **k: {"position": n, "name": "x", "item": "/x", **k}
    assert check({"itemListElement": [step(1), {"position": 2, "name": "Fern"}]}) == [], "the last URL is optional"
    assert check({"itemListElement": step(1)}) == ["breadcrumb: fewer than two steps"]
    assert check({"itemListElement": [step(1, item=None), step(3, name="")]}) == [
        "breadcrumb: positions are not 1, 2, 3", "breadcrumb: step 1 has no URL", "breadcrumb: step 2 has no name"]


class TestVisible:
    def test_name_and_price(self, load):
        check = load("richdata.py").visible_problems
        assert check("<nav>£42</nav><main>A FERN for £42.00</main>", PRODUCT) == []
        assert check("<main>Pot, £420, 42 cm</main>", PRODUCT) == ["not on the page: name", "not on the page: price"]
        big = {**PRODUCT, "offers": {"price": "1200"}}
        assert check("<main>Fern £1,200.</main>", big) == []

    @pytest.mark.parametrize("text,ok", [("Rated 4.9.", True), ("14.9 cm", False), ("4.95", False), ("4.9", True)])
    def test_rating_is_the_whole_number(self, load, text, ok):
        node = {"aggregateRating": {"ratingValue": 4.9}}
        assert (load("richdata.py").visible_problems(f"<main>{text}</main>", node) == []) is ok


def test_types_can_be_lists(load):
    html = ld({"@type": ["Store", "GardenStore"], "review": {"@type": "Review"}}) + ld({"@type": ["FAQPage"]})
    assert load("richdata.py").check(html) == ["own rating: cannot show stars", "retired: FAQPage"]


def test_finding_complete_markup_can_still_give_the_wrong_price(load):
    m = load("richdata.py")
    pages = {f.stem: f.read_text(encoding="utf-8") for f in (DATA / "week8/pages").glob("*.html")}
    assert {name: m.check(html) for name, html in pages.items()} == {
        "monstera": [], "aloe": ["not on the page: rating"], "delivery": ["retired: FAQPage"],
        "golden-pothos": ["product: no price above zero"], "leeds": ["own rating: cannot show stars"],
        "peace-lily": ["product: no priceCurrency"], "spider-plant": ["invalid JSON"],
        "snake-plant": ["not on the page: price", "breadcrumb: positions are not 1, 2, 3"],
        "zz-plant": ["product: no image", "breadcrumb: fewer than two steps"]}
    snake = next(n for n in m.nodes(pages["snake-plant"])[0] if n["@type"] == "Product")
    assert m.product_problems(snake) == [], "every required field is there. It says £19, and the page says £24"

import pytest

from seolab import load_csv, load_json

PAGE = {"status": 200, "location": None, "text": "Add to basket", "availability": "https://schema.org/InStock"}
OUT = {**PAGE, "text": "OUT OF STOCK until May", "availability": "OutOfStock"}


def test_availability(load):
    f = load("stockstate.py").availability
    assert [f("https://schema.org/InStock"), f("OutOfStock"), f(None), f("")] == ["InStock", "OutOfStock", None, None]


@pytest.mark.parametrize("state,response,want", [
    ("in_stock", PAGE, []),
    ("in_stock", {**PAGE, "availability": None}, []),
    ("in_stock", OUT, ["page says it is out of stock", "markup says OutOfStock"]),
    ("back_soon", OUT, []),
    ("back_soon", PAGE, ["page does not say it is out of stock", "markup says InStock"]),
    ("back_soon", {**OUT, "status": 404}, ["should return 200"]),
    ("gone", {**PAGE, "status": 410}, []),
    ("gone", OUT, ["should return 404 or 410"]),
    ("gone", {**PAGE, "status": 301, "location": "/"}, ["should return 404 or 410"]),
    ("replaced", {**PAGE, "status": 308, "location": "/new"}, []),
    ("replaced", {**PAGE, "status": 302, "location": "/new"}, ["should redirect for good to its replacement"]),
    ("replaced", {**PAGE, "status": 301, "location": "/"}, ["redirects to the wrong page"]),
])
def test_each_state(load, state, response, want):
    assert load("stockstate.py").problems({"state": state, "replacement": "/new"}, response) == want


def test_groups(load):
    check = load("stockstate.py").group_problems
    good = {"name": "Pot", "productGroupID": "P1", "hasVariant": [{"sku": "a", "url": "/a"}, {"sku": "b", "url": "/b"}]}
    assert check(good) == []
    assert check({}) == ["group: no name", "group: no productGroupID", "group: fewer than two variants"]
    assert check({**good, "hasVariant": [{"sku": "a"}, {"sku": "a"}, {"url": "/c"}]}) == [
        "variant: no sku", "variant: repeated sku", "variant: no url"], "two missing URLs are not a repeat"


def test_finding_half_of_the_pages_disagree_with_the_stock(load):
    m, responses = load("stockstate.py"), load_json("week8/responses.json")
    found = {i["path"]: m.problems(i, responses[i["path"]]) for i in load_csv("week8/stock.csv")}
    assert len(found) == 10
    assert {path: p for path, p in found.items() if p} == {
        "/plants/snake-plant": ["markup says OutOfStock"], "/plants/zz-plant": ["markup says InStock"],
        "/plants/calathea": ["should return 200"], "/pots/blue": ["redirects to the wrong page"],
        "/plants/orchid": ["should return 404 or 410"]}, \
        "the calathea will be back in stock, so its page should have stayed"

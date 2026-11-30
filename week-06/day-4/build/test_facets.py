from collections import Counter

from seolab import load_csv

FILTERS = {"light": ["low", "medium", "bright"], "size": ["small", "medium", "large"],
           "water": ["rarely", "sometimes", "often"], "price": ["under-20", "20-to-50", "over-50"]}
TWO = {"size": ["small"], "light": ["low", "bright"]}
PLANTS = [{"name": "B", "light": "low bright", "size": "small"}, {"name": "A", "light": "low", "size": "small"},
          {"name": "C", "light": "brighter", "size": "small"}]


def test_selections(load):
    got = load("facets.py").selections(TWO)
    assert len(got) == 5 and {} not in got
    for want in ({"size": "small"}, {"light": "low"}, {"light": "bright"}, {"light": "low", "size": "small"},
                 {"light": "bright", "size": "small"}):
        assert want in got


def test_url_order_is_fixed(load):
    m = load("facets.py")
    assert m.make_url({"size": "small", "light": "low"}) == "/plants?light=low&size=small", \
        "one choice should have only one URL"
    assert m.make_url({"size": "small"}, path="/pots") == "/pots?size=small"


def test_matching_needs_every_whole_value(load):
    m = load("facets.py")
    assert m.matching(PLANTS, {"light": "low", "size": "small"}) == ["A", "B"]
    assert m.matching(PLANTS, {"light": "bright"}) == ["B"], "'brighter' is a different value"


def test_any_order(load):
    assert load("facets.py").any_order_count([{"a": 1}, {"a": 1, "b": 1}, {"a": 1, "b": 1, "c": 1}]) == 1 + 2 + 6


def test_classify(load):
    searches = [{"filters": "light=low"}, {"filters": "light=bright"}]
    assert load("facets.py").classify(PLANTS[:2], {"light": ["low", "medium", "bright"], "size": ["small"]},
                                      searches, minimum=2) == {
        "/plants?light=low": "consider", "/plants?light=bright": "too few", "/plants?light=medium": "empty",
        "/plants?size=small": "no search", "/plants?light=low&size=small": "no search",
        "/plants?light=bright&size=small": "too few", "/plants?light=medium&size=small": "empty"}


def test_finding_11_plants_make_255_urls_and_5_are_worth_considering(load):
    m, plants = load("facets.py"), load_csv("week6/plants.csv")
    chosen = m.selections(FILTERS)
    assert (len(plants), len(chosen), m.any_order_count(chosen)) == (11, 255, 2712), \
        "255 URLs if the order is fixed, and 2,712 if it is not"
    labels = m.classify(plants, FILTERS, load_csv("week6/filter_searches.csv"))
    assert Counter(labels.values()) == {"empty": 150, "too few": 79, "no search": 21, "consider": 5}
    assert sorted(u for u, label in labels.items() if label == "consider") == [
        "/plants?light=bright", "/plants?light=low", "/plants?light=low&size=medium", "/plants?size=large",
        "/plants?size=small"], "and /plants/low-light already does the job of one of these"
    assert labels["/plants?light=low&size=large"] == "empty", "people search for it, but no plant matches"

import pytest

from seolab import load_csv, load_json

SLOW = {"ttfb": 800, "load_start": 2400, "load_end": 3600, "lcp": 4000, "element": "img"}


def test_split_adds_up(load):
    parts = load("waterfall.py").split(SLOW)
    assert parts == {"ttfb": 800, "load delay": 1600, "load time": 1200, "render delay": 400}
    assert sum(parts.values()) == SLOW["lcp"]


def test_text_has_nothing_to_load(load):
    run = {"ttfb": 700, "load_start": None, "load_end": None, "lcp": 1950, "element": "text"}
    assert load("waterfall.py").split(run) == {"ttfb": 700, "load delay": 0, "load time": 0, "render delay": 1250}


@pytest.mark.parametrize("change,want", [
    ({}, "load delay"),
    ({"ttfb": 2300}, "ttfb"),
    ({"load_start": 900, "load_end": 3800}, "load time"),
    ({"load_start": 900, "load_end": 1500}, "render delay"),
    ({"load_start": None, "load_end": None}, "render delay"),
    ({"lcp": 2500, "load_start": 1800, "load_end": 2300}, None),
])
def test_first_fix(load, change, want):
    assert load("waterfall.py").first_fix({**SLOW, **change}) == want


def test_a_good_page_has_no_first_fix_even_if_its_shares_look_odd(load):
    assert load("waterfall.py").first_fix({"ttfb": 100, "load_start": 2000, "load_end": 2100, "lcp": 2200}) is None


def test_ties_go_to_the_first_part(load):
    run = {"ttfb": 2000, "load_start": 2000, "load_end": 4000, "lcp": 4000}
    assert load("waterfall.py").first_fix(run) == "ttfb"


def test_compare(load):
    compare = load("waterfall.py").compare
    assert [compare(2500, 2500), compare(2501, 2501), compare(1000, 3000), compare(3000, 1000)] == [
        "both good", "both slow", "only the lab is good", "only the field is good"]


def test_finding_the_fast_laptop_hid_the_late_image(load):
    m = load("waterfall.py")
    runs = {(r["template"], r["run"]): r for r in load_json("week7/lab.json")}
    field = next(float(r["lcp_p75"]) for r in load_csv("week7/summary.csv")
                 if (r["template"], r["device"]) == ("product", "mobile"))
    assert m.compare(runs[("product", "fast")]["lcp"], field) == "only the lab is good"
    assert m.compare(runs[("product", "phone")]["lcp"], field) == "both slow", "a slow phone shows the problem too"
    assert m.split(runs[("product", "phone")])["load delay"] == 1670
    assert {key: m.first_fix(run) for key, run in runs.items() if m.first_fix(run)} == {
        ("product", "phone"): "load delay", ("gift", "phone"): "ttfb"}

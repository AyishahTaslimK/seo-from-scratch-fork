import random

import pytest

from seolab import load_csv


def rows(n, lcp=1000, inp=100, cls=0.05):
    return [{"template": "t", "device": "mobile", "lcp_ms": str(lcp), "inp_ms": str(inp), "cls": str(cls)}] * n


@pytest.mark.parametrize("values,want", [([8, 1, 7, 2, 6, 3, 5, 4], 6), ([1], 1), ([1, 2, 3, 4, 5], 4), ([10, 20], 20)])
def test_p75(load, values, want):
    before = list(values)
    assert load("vitals.py").p75(values) == want
    assert values == before, "do not change the list you were given"


@pytest.mark.parametrize("metric,value,want", [
    ("lcp_ms", 2500, "good"), ("lcp_ms", 2501, "needs improvement"), ("lcp_ms", 4000, "needs improvement"),
    ("lcp_ms", 4001, "poor"), ("inp_ms", 200, "good"), ("inp_ms", 501, "poor"), ("cls", 0.1, "good"),
    ("cls", 0.25, "needs improvement"), ("cls", 0.26, "poor")])
def test_limits_are_included(load, metric, value, want):
    assert load("vitals.py").rating(metric, value) == want


def test_phones_and_computers_stay_apart(load):
    data = [{"template": "a", "device": "mobile", "n": 1}, {"template": "a", "device": "desktop", "n": 2},
            {"template": "a", "device": "mobile", "n": 3}]
    assert load("vitals.py").groups(data) == {("a", "mobile"): [data[0], data[2]], ("a", "desktop"): [data[1]]}


def test_verdict(load):
    verdict = load("vitals.py").verdict
    assert verdict(rows(75)) == {
        "lcp_ms": {"p75": 1000, "rating": "good"}, "inp_ms": {"p75": 100, "rating": "good"},
        "cls": {"p75": 0.05, "rating": "good"}, "passes": True}
    assert verdict(rows(75, inp=201))["passes"] is False, "one metric that is not good is enough to fail"
    assert verdict(rows(74)) is None
    assert verdict(rows(2), minimum=2)["passes"] is True


def test_numbers_are_sorted_as_numbers(load):
    mixed = rows(40, lcp=900) + rows(40, lcp=12000)
    random.Random(1).shuffle(mixed)
    assert load("vitals.py").verdict(mixed)["lcp_ms"]["p75"] == 12000, "as text, '900' comes after '12000'"


def test_finding_the_average_hides_slow_product_pages(load):
    m = load("vitals.py")
    data = m.groups(load_csv("week7/field.csv"))
    product = data[("product", "mobile")]
    mean = sum(float(r["lcp_ms"]) for r in product) / len(product)
    result = m.verdict(product)
    assert round(mean) == 2420 and m.rating("lcp_ms", mean) == "good", "the average is under 2.5 seconds"
    assert result["lcp_ms"] == {"p75": 3904, "rating": "needs improvement"}, \
        "but at the 75th percentile, it takes 3.9 seconds"
    verdicts = {key: m.verdict(group) for key, group in data.items()}
    assert verdicts[("gift", "mobile")] is None, "14 loads are too few to judge"
    assert sorted(key for key, v in verdicts.items() if v and not v["passes"]) == [
        ("category", "mobile"), ("guide", "desktop"), ("guide", "mobile"), ("product", "mobile")]
    assert verdicts[("category", "mobile")]["inp_ms"] == {"p75": 340, "rating": "needs improvement"}
    assert verdicts[("guide", "mobile")]["cls"] == {"p75": 0.206, "rating": "needs improvement"}

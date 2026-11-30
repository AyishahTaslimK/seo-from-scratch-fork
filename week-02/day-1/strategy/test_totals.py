import pytest

from seolab import load_csv


def test_by_hand(load):
    rows = [{"clicks": "9", "impressions": "90", "position": "2.0"},
            {"clicks": "3", "impressions": "10", "position": "12.0"}]
    assert load("totals.py").summary(rows) == {"clicks": 12, "impressions": 100, "ctr": 0.12,
                                               "position": pytest.approx(3.0)}, \
        "CTR is 12 / 100. Averaging the two rows would give 20%"


def test_nothing_shown(load):
    assert load("totals.py").summary([]) == {"clicks": 0, "impressions": 0, "ctr": 0.0, "position": None}


def test_finding_one_new_search_moves_the_total(load):
    summary = load("totals.py").summary
    rows = load_csv("gsc/queries.csv")
    before = summary([r for r in rows if r["period"] == "before"])
    after = summary([r for r in rows if r["period"] == "after"])
    same = summary([r for r in rows if r["period"] == "after" and r["query"] != "houseplants"])
    assert [round(x["position"], 2) for x in (before, after, same)] == [7.90, 14.82, 6.25], \
        "leave out the new search, 'houseplants', and position got better"

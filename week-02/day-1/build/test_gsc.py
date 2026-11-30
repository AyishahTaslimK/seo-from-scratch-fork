import pytest

from seolab import load_csv

ROWS = [{"query": "a", "clicks": "9", "impressions": "90", "position": "2.0"},
        {"query": "b", "clicks": "3", "impressions": "10", "position": "12.0"}]


def period(name):
    return [r for r in load_csv("gsc/queries.csv") if r["period"] == name]


class TestTotals:
    def test_weighted_position(self, load):
        assert load("gsc.py").totals(ROWS) == {"clicks": 12, "impressions": 100, "ctr": 0.12,
                                               "position": pytest.approx(3.0)}, \
            "CTR is 12 / 100. Averaging the two rows would give 20%"

    def test_nothing_shown(self, load):
        empty = {"clicks": 0, "impressions": 0, "ctr": 0.0, "position": None}
        assert load("gsc.py").totals([]) == empty
        assert load("gsc.py").totals([{"clicks": "0", "impressions": "0", "position": "0"}]) == empty, \
            "Search Console exports a missing position as 0. It does not mean better than first"

    def test_plain_mean(self, load):
        assert load("gsc.py").mean_position(ROWS) == 7.0, "the wrong answer, next to the right one: 3.0"
        assert load("gsc.py").mean_position([]) is None


def test_shared_searches(load):
    other = [{"query": "b"}, {"query": "c"}]
    assert load("gsc.py").shared_searches(ROWS, other) == ([ROWS[1]], [other[0]])


def test_finding_three_positions_tell_three_stories(load):
    m = load("gsc.py")
    before, after = period("before"), period("after")
    assert [m.mean_position(r) for r in (before, after)] == pytest.approx([7.475, 7.025]), \
        "each row counted once: a little better"
    assert [round(m.totals(r)["position"], 2) for r in (before, after)] == [7.90, 14.82], \
        "weighted by impressions: much worse"
    assert [round(m.totals(r)["position"], 2) for r in m.shared_searches(before, after)] == [7.90, 6.25], \
        "the same searches in both periods: clearly better. One new search moved the total"

from math import log

import pytest

from seolab import load_csv, load_json


def rows(*pages):
    """Each page: (page, pair, group, clicks before, clicks after)."""
    return [{"page": p, "pair": str(n), "group": g, "week": w, "clicks": str(c)}
            for p, n, g, before, after in pages for w, c in (("w1", before), ("w2", after))]


def test_changes_survive_zero_clicks(load):
    m = load("effect.py")
    found = m.changes(rows(("/a", 1, "test", 9, 19), ("/b", 1, "control", 0, 0)), ["w1"], ["w2"])
    assert found == {"/a": pytest.approx(log(2)), "/b": 0}
    two = [{"page": "/a", "week": w, "clicks": c} for w, c in (("w1", "1"), ("w2", "5"), ("w3", "7"))]
    assert m.changes(two, ["w1", "w2"], ["w3"]) == {"/a": pytest.approx(log(2))}, "use averages for each week"


def test_each_page_is_compared_with_its_own_pair(load):
    data = rows(("/t10", 10, "test", 9, 39), ("/c10", 10, "control", 9, 19), ("/t2", 2, "test", 9, 9),
                ("/c2", 2, "control", 9, 4))
    assert load("effect.py").pair_differences(data, ["w1"], ["w2"]) == pytest.approx([log(2), log(2)])
    data = rows(("/t10", 10, "test", 9, 9), ("/c10", 10, "control", 9, 19), ("/t2", 2, "test", 9, 39),
                ("/c2", 2, "control", 9, 9))
    assert load("effect.py").pair_differences(data, ["w1"], ["w2"]) == pytest.approx([log(4), -log(2)]), \
        "pair 2 comes before pair 10, and you cannot swap control pages"


def test_control_pages_are_never_chosen_by_their_results(load):
    data = rows(("/t1", 1, "test", 9, 19), ("/c1", 1, "control", 9, 19), ("/t2", 2, "test", 9, 19),
                ("/c2", 2, "control", 9, 4))
    assert load("effect.py").pair_differences(data, ["w1"], ["w2"]) == pytest.approx([0, log(4)]), \
        "/c2 did worse, but that does not make it the control page for /t1"


def test_before_after_ignores_the_control_pages(load):
    m = load("effect.py")
    data = rows(("/t", 1, "test", 10, 12), ("/c", 1, "control", 100, 900), ("/u", 2, "test", 30, 32))
    assert m.before_after(data, ["w1"], ["w2"]) == 10.0
    assert (m.percent(log(1.25)), m.percent(0), m.mean([1, 2])) == (25.0, 0.0, 1.5)


class TestChance:
    def test_p_value(self, load):
        p = load("effect.py").p_value
        assert p([0.1] * 12) < 0.01, "all 12 pairs agree, which rarely happens by chance"
        assert p([0.1, -0.1] * 6) == 1, "the average is 0, so every flip is at least as big"
        assert p([0.1] * 12, null=0.1) == 1, "this is exactly what an effect of 0.1 would give"
        assert p([0.2]) == 1, "one pair cannot rule out chance"
        assert p([0.1] * 12, flips=10) == pytest.approx(1 / 11, abs=0.1), "never return 0"
        assert p([0.1] * 12, flips=10) > 0

    def test_interval(self, load):
        interval = load("effect.py").interval
        low, high = interval([log(1.2) + step for step in (-0.03, -0.02, -0.01, 0.01, 0.02, 0.03)] * 2)
        assert 17 <= low <= 20 <= high <= 23
        assert interval([2.0] * 12) is None, "the real effect is much bigger than +40%"

    def test_more_looks_mean_more_false_alarms(self, load):
        one, two = [0.1, -0.2, 0.3, 0.1, -0.1, 0.2, -0.3, 0.2] * 2, [0.3, 0.1, -0.2, 0.2, 0.1, -0.1, 0.2, -0.3] * 2
        m = load("effect.py")
        same = m.false_alarms([one, one])
        assert same["last"] == same["any"] <= 5, "use the same signs for every look"
        different = m.false_alarms([one, two])
        assert different["any"] > different["last"]


def test_finding_the_season_looks_like_a_win(load):
    m, data, want = load("effect.py"), load_csv("week11/test_weeks.csv"), load_json("week11/results.json")
    weeks = sorted({r["week"] for r in data})
    found = m.pair_differences(data, weeks[8:12], weeks[12:])
    assert (m.before_after(data, weeks[8:12], weeks[12:]), m.percent(m.mean(found))) == (12.7, 4.9)
    low, high = m.interval(found)
    assert abs(low - want["test"]["low"]) <= 1 and abs(high - want["test"]["high"]) <= 1, "about -1% to +12%"
    assert low <= 0 < high, "the data does not rule out 0"
    placebo = m.pair_differences(data, weeks[:4], weeks[4:8])
    assert (m.before_after(data, weeks[:4], weeks[4:8]), m.percent(m.mean(placebo))) == (40.0, 2.4), \
        "nothing changed on these pages, but their clicks rose by 40%"


def test_finding_four_looks_more_than_double_the_false_alarms(load):
    m, data = load("effect.py"), load_csv("week11/test_weeks.csv")
    weeks = sorted({r["week"] for r in data})
    looks = [m.pair_differences(data, weeks[:4], weeks[4:4 + n]) for n in range(1, 5)]
    alarms = m.false_alarms(looks)
    assert 4 <= alarms["last"] <= 6 and 9 <= alarms["any"] <= 15, "with the reference code, 5.0% becomes 11.7%"

import pytest

from seolab import load_csv


def test_recent_and_seasonal(load):
    m = load("forecast.py")
    history = list(range(1, 61))
    assert m.recent(history, 2) == [58.5, 58.5]
    growth = sum(range(53, 61)) / sum(range(1, 9))
    assert m.seasonal(history, 3) == pytest.approx([9 * growth, 10 * growth, 11 * growth]), \
        "the first week to forecast is one week after the last, so use the week 52 before that"


def test_error_is_a_share_of_what_happened(load):
    assert load("forecast.py").error([100, 50], [110, 40]) == pytest.approx(15)


def test_backtest_never_sees_the_weeks_it_forecasts(load):
    seen = []

    def method(history, horizon):
        seen.append(list(history))
        return [2] * horizon

    found = load("forecast.py").backtest(list(range(1, 12)), method, horizon=3, first=4)
    assert seen == [[1, 2, 3, 4], [1, 2, 3, 4, 5, 6, 7]], "keep the weeks that you will check out of the forecast"
    assert [(t["end"], t["ratio"]) for t in found] == [(4, 3.0), (7, 4.5)]
    assert found[0]["error"] == pytest.approx(100 * (3 / 5 + 4 / 6 + 5 / 7) / 3)


def test_backtest_uses_the_last_full_period(load):
    assert len(load("forecast.py").backtest([1] * 10, lambda h, n: [1] * n, horizon=3, first=4)) == 2


def test_spread_and_covered(load):
    m = load("forecast.py")
    tests = [{"ratio": r} for r in (0.8, 1.2, 1.0, 1.2, 0.79, 1.21)]
    assert m.spread([10, 20], tests[:3]) == {"low": 24, "expected": 30, "high": 36}
    assert (m.covered(tests, check=4), m.covered(tests, check=2)) == (2, 0)


def test_finding_recent_weeks_forecast_the_wrong_season(load):
    m, rows = load("forecast.py"), load_csv("week11/weekly.csv")
    weeks = sorted({r["week"] for r in rows})
    tools = [sum(int(r["clicks"]) for r in rows if r["week"] == w and r["section"] == "tools") for w in weeks]
    tests = {name: m.backtest(tools, getattr(m, name)) for name in ("recent", "seasonal")}
    averages = {name: round(sum(t["error"] for t in found) / len(found), 1) for name, found in tests.items()}
    assert averages == {"recent": 35.9, "seasonal": 6.8}, "each method has 12 tests"
    assert m.spread(m.seasonal(tools, 8), tests["seasonal"]) == {"low": 6151, "expected": 6531, "high": 6892}
    assert m.covered(tests["seasonal"]) == 4, "four out of four is encouraging, but it is only four"

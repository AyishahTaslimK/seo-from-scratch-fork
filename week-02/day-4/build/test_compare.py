from datetime import date

import pytest

from seolab import load_csv


class TestWindows:
    def test_dates(self, load):
        assert load("compare.py").windows("2026-10-26") == {
            "now": ("2026-10-26", "2026-11-22"), "previous": ("2026-09-28", "2026-10-25"),
            "last_year": ("2025-10-27", "2025-11-23"), "last_year_previous": ("2025-09-29", "2025-10-26")}

    def test_every_window_starts_on_the_same_weekday(self, load):
        starts = [date.fromisoformat(w[0]).weekday() for w in load("compare.py").windows("2026-10-26").values()]
        assert len(set(starts)) == 1, "move back 364 days, not 365, to keep the weekdays the same"

    def test_whole_weeks_only(self, load):
        windows = load("compare.py").windows
        assert windows("2026-10-26", days=7)["previous"] == ("2026-10-19", "2026-10-25")
        with pytest.raises(ValueError):
            windows("2026-10-26", days=30)


def test_paired_uses_only_pages_in_both(load):
    before, after = {"a": 10, "b": 10, "c": 10, "gone": 5}, {"a": 11, "b": 9, "c": 10, "new": 99}
    paired = load("compare.py").paired
    assert paired(before, after) == {"up": ["a"], "down": ["b"], "same": ["c"]}
    assert paired(before, after, factor=1.2) == {"up": [], "down": ["a", "b", "c"], "same": []}


def test_page_clicks_and_factor(load):
    m = load("compare.py")
    rows = [{"period": "x", "page": "a", "clicks": "10"}, {"period": "x", "page": "gone", "clicks": "90"},
            {"period": "y", "page": "a", "clicks": "12"}]
    assert m.page_clicks(rows, "x") == {"a": 10, "gone": 90}
    assert m.season_factor(rows, ("x", "y")) == pytest.approx(1.2), "leave out pages that are in only one period"


def test_finding_six_of_the_19_rises_were_no_more_than_the_season(load):
    m = load("compare.py")
    pages = load_csv("gsc/pages.csv")
    before, after = m.page_clicks(pages, "before"), m.page_clicks(pages, "after")
    factor = m.season_factor(pages)
    assert round(factor, 3) == 1.138, "page clicks rose 13.8% between the same weeks last year"
    assert [len(v) for v in m.paired(before, after).values()] == [19, 3, 0]
    assert [len(v) for v in m.paired(before, after, factor).values()] == [13, 9, 0]

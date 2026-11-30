import pytest

from seolab import load_csv


def row(week, clicks, section="a", device="M", impressions=None, position="5.0"):
    return {"week": week, "section": section, "device": device, "clicks": str(clicks),
            "impressions": str(impressions if impressions is not None else clicks * 10), "position": position}


def year(now_clicks, then=100):
    """Eight weeks this year, with the same weeks last year."""
    weeks = [f"2026-01-{d:02}" for d in (5, 12, 19, 26)] + [f"2026-02-{d:02}" for d in (2, 9, 16, 23)]
    old = ["2025-01-06", "2025-01-13", "2025-01-20", "2025-01-27", "2025-02-03", "2025-02-10", "2025-02-17", "2025-02-24"]
    return weeks, [row(w, c) for w, c in zip(weeks, now_clicks)] + [row(w, then) for w in old]


def test_basics(load):
    m = load("drop.py")
    assert m.last_year("2026-11-02") == "2025-11-03", "both are Mondays"
    rows = [row("2026-01-05", 3), row("2026-01-12", 4, impressions=7)]
    assert (m.total(rows, ["2026-01-05", "2026-01-12"]), m.total(rows, ["2026-01-12"], "impressions"), m.total([], ["x"])) == (7, 7, 0)
    assert (m.percent(7, 8), m.percent(3, 0)) == (-12.5, None)


def test_the_season_is_taken_out(load):
    rows = [row("2025-01-06", 200), row("2025-01-13", 100), row("2026-01-05", 400), row("2026-01-12", 150)]
    assert load("drop.py").compare(rows, ["2026-01-05"], ["2026-01-12"]) == {
        "change": -62.5, "last_year": -50.0, "unexplained": -50}, "we expected 200 clicks, and got 150"


def test_segments_put_the_biggest_loss_first(load):
    rows = [row("2026-01-05", 50, "new")]
    for section, now in (("b", 90), ("a", 90), ("c", 20)):
        rows += [row("2025-01-06", 100, section), row("2025-01-13", 100, section), row("2026-01-05", 100, section),
                 row("2026-01-12", now, section)]
    found = load("drop.py").segments(rows, ["2026-01-05"], ["2026-01-12"], names=("section",))
    assert [(key, c["unexplained"]) for key, c in found] == [(("c",), -80), (("a",), -10), (("b",), -10)]


def test_metrics_are_weighted(load):
    rows = [row("2026-01-05", 10, impressions=100, position="2.0"), row("2026-01-05", 10, "b", impressions=300, position="6.0"),
            row("2026-01-12", 20, impressions=200, position="7.5")]
    assert load("drop.py").metrics(rows, ["2026-01-05"], ["2026-01-12"]) == {
        "impressions": -50.0, "ctr": 100.0, "position": 2.5}


@pytest.mark.parametrize("clicks, want", [
    ([100, 100, 100, 100, 50, 100, 70, 60], "2026-02-16"), ([100, 100, 100, 100, 100, 100, 100, 79], "2026-02-23"),
    ([100, 100, 100, 100, 50, 50, 50, 80], None), ([50, 50, 50, 50, 45, 45, 39, 39], "2026-02-16")])
def test_a_bad_week_must_last(load, clicks, want):
    weeks, rows = year(clicks)
    assert load("drop.py").first_bad_week(rows, weeks[:4]) == want


def test_finding_one_segment_fell_before_the_update(load):
    m, rows = load("drop.py"), load_csv("week11/weekly.csv")
    weeks = sorted({r["week"] for r in rows})
    before, now = weeks[-8:-4], weeks[-4:]
    assert m.compare(rows, before, now) == {"change": -24.1, "last_year": -9.9, "unexplained": -716}
    key, worst = m.segments(rows, before, now)[0]
    assert (key, worst["unexplained"]) == (("guides", "MOBILE"), -849), "the other three did better than expected"
    guides = [r for r in rows if (r["section"], r["device"]) == key]
    assert m.metrics(guides, before, now) == {"impressions": -64.1, "ctr": -1.1, "position": 0.1}
    assert m.first_bad_week(guides, weeks[-12:-4]) == "2026-11-02", "the core update started on 10 November"

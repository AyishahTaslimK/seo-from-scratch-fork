from seolab import load_csv


def rows_for(period):
    return [r for r in load_csv("gsc/queries.csv") if r["period"] == period]


def test_is_brand(load):
    m = load("segment.py")
    assert m.is_brand("QUILLFERN leeds") and not m.is_brand("fern")
    assert m.is_brand("quill fern", names=("quillfern", "quill fern")), "people misspell names"


def test_segment_adds_up(load):
    rows = [{"d": "x", "clicks": "1", "impressions": "10"}, {"d": "y", "clicks": "2", "impressions": "20"},
            {"d": "x", "clicks": "3", "impressions": "30"}]
    assert load("segment.py").segment(rows, lambda r: r["d"]) == {
        "x": {"clicks": 4, "impressions": 40}, "y": {"clicks": 2, "impressions": 20}}


def test_compare_handles_new_and_lost_segments(load):
    before = [{"d": "old", "clicks": "4", "impressions": "9"}]
    after = [{"d": "new", "clicks": "5", "impressions": "9"}]
    assert load("segment.py").compare_segments(before, after, lambda r: r["d"]) == [
        {"segment": "old", "before": 4, "after": 0, "change": -4, "percent": -1.0},
        {"segment": "new", "before": 0, "after": 5, "change": 5, "percent": None}]


def test_finding_every_simple_split_rose_and_one_combined_segment_fell(load):
    m = load("segment.py")
    before, after = rows_for("before"), rows_for("after")
    for key in (lambda r: m.is_brand(r["query"]), lambda r: r["device"], lambda r: r["country"]):
        assert all(s["change"] > 0 for s in m.compare_segments(before, after, key)), \
            "by brand, by device and by country, every segment rose"
    both = m.compare_segments(before, after, lambda r: (m.is_brand(r["query"]), r["device"]))
    worst = both[0]
    assert worst["segment"] == (False, "MOBILE"), "searches without the shop's name, on phones"
    assert (worst["before"], worst["after"], round(worst["percent"], 3)) == (1509, 1224, -0.189)
    assert all(s["change"] > 0 for s in both[1:])

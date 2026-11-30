from seolab import read_table

SECTIONS = {"The forecast": 0, "How we tested it": 60, "What could break it": 50, "What we will not say": 40}
WANT = {"low": 6151, "expected": 6531, "high": 6892}


def test_the_forecast_is_a_range(written):
    rows = {r.get("Case", "").lower(): r for r in read_table(written("FORECAST.md", SECTIONS)["The forecast"])}
    assert list(rows) == list(WANT), "write low, expected and high, in that order"
    for case, row in rows.items():
        assert abs(int(row["Clicks"].replace(",", "")) - WANT[case]) <= 5, f"check the clicks for {case!r}"
        assert len(row["What must be true"].split()) >= 10, case


def test_finding_recent_weeks_forecast_the_wrong_season(written):
    text = written("FORECAST.md", SECTIONS)["How we tested it"]
    for number in ("6.8%", "12"):
        assert number in text, f"this section needs {number}"
    assert any(n in text for n in ("35.9%", "36.0%", "36%")), "this section needs the recent method's average error"


def test_limits(written):
    parts = written("FORECAST.md", SECTIONS)
    assert "95%" in parts["What we will not say"]
    assert len({w for w in ("update", "template", "price", "weather", "stock", "demand", "competitor", "offer")
                if w in parts["What could break it"].lower()}) >= 2, "name at least two things that could change"

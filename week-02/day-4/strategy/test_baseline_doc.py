SECTIONS = {"The dates": 40, "The numbers": 80, "Allowing for the season": 60, "The next question": 40}


def test_sections(written):
    written("BASELINE.md", SECTIONS)


def test_dates(written):
    text = written("BASELINE.md", SECTIONS)["The dates"]
    assert "364" in text and "weekday" in text.lower(), "say what 364 days keeps the same"


def test_finding_numbers(written):
    text = written("BASELINE.md", SECTIONS)["The numbers"].replace(",", "")
    for number in ("4307", "5877", "7.90", "14.82", "6.25", "1509", "1224"):
        assert number in text, f"the numbers section needs {number}"


def test_finding_season(written):
    text = written("BASELINE.md", SECTIONS)["Allowing for the season"]
    for number in ("13.8", "19", "13", "22"):
        assert number in text, f"the season section needs {number}"

import re

SECTIONS = {"In short": 50, "What changed": 100, "How sure we are": 80, "What we should ask next": 50,
            "My own site": 25}


def test_sections(written):
    written("BASELINE_REPORT.md", SECTIONS)


def test_the_fall_is_in_the_summary(written):
    text = written("BASELINE_REPORT.md", SECTIONS)["In short"].lower()
    assert "phone" in text or "mobile" in text, "the owner may stop reading here, so mention the fall"


def test_numbers(written):
    parts = written("BASELINE_REPORT.md", SECTIONS)
    changed = parts["What changed"].replace(",", "")
    for number in ("4307", "5877", "7.90", "14.82", "6.25", "1509", "1224"):
        assert number in changed, f"'What changed' needs {number}"
    sure = parts["How sure we are"]
    assert "18" in sure and "13.8" in sure, "give the unlisted share and last year's seasonal rise"


def test_no_causes_yet(written):
    text = " ".join(written("BASELINE_REPORT.md", SECTIONS).values()).lower()
    assert "because of the" not in text and "caused by" not in text, "nothing here shows a cause"


def test_own_site_has_a_date(written):
    text = written("BASELINE_REPORT.md", SECTIONS)["My own site"]
    assert re.search(r"20\d\d", text) and "verif" in text.lower(), "when was your property verified?"

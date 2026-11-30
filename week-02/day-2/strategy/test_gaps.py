SECTIONS = {"The gap in clicks": 60, "The gap in impressions": 60, "What I must not say": 60}


def test_finding_clicks(written):
    text = written("GAPS.md", SECTIONS)["The gap in clicks"].replace(",", "")
    for number in ("5877", "4809", "1068", "18"):
        assert number in text, f"the clicks section needs {number}"
    assert "priva" in text.lower() or "anonym" in text.lower(), "say why some searches are left out"


def test_finding_impressions(written):
    text = written("GAPS.md", SECTIONS)["The gap in impressions"].replace(",", "")
    for number in ("120357", "127973", "7616"):
        assert number in text, f"the impressions section needs {number}"


def test_three_corrections(written):
    text = written("GAPS.md", SECTIONS)["What I must not say"]
    items = [line for line in text.splitlines() if line.strip().startswith(("-", "1.", "2.", "3."))]
    assert len(items) >= 3, "write three list items, each with its correction"

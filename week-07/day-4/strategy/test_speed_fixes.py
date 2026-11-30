from seolab import read_table

SECTIONS = {"Four parts": 50, "The fixes": 0, "Field and lab": 60, "What I do not know yet": 50}
METRIC = {"product": "lcp", "category": "inp", "guide": "cls", "gift": "not enough data"}


def test_finding_the_image_starts_late(written):
    text = written("SPEED_FIXES.md", SECTIONS)["Four parts"].replace(",", "")
    for number in ("780", "1670", "1250", "250", "3950"):
        assert number in text, f"show the sum that gives {number}"
    assert "load delay" in text.lower()


def test_each_template_has_its_own_evidence(written):
    rows = {r.get("Template"): r for r in read_table(written("SPEED_FIXES.md", SECTIONS)["The fixes"])}
    assert set(rows) == set(METRIC)
    for template, metric in METRIC.items():
        row = rows[template]
        assert row["Metric"].lower() == metric, f"{template}: use the field data, not just the lab"
        assert any(c.isdigit() for c in row["Evidence"]) and len(row["Evidence"].split()) >= 5, template
        assert len(row["Next step"].split()) >= 5, template
    assert "lazy" in rows["product"]["Next step"].lower(), "look at how the main image is loaded"


def test_explanations(written):
    parts = written("SPEED_FIXES.md", SECTIONS)
    assert "1480" in parts["Field and lab"].replace(",", "") and "3904" in parts["Field and lab"].replace(",", "")
    assert "INP" in parts["What I do not know yet"]

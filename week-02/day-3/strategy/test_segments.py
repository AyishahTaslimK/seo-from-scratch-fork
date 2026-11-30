from seolab import read_table

SECTIONS = {"The total": 30, "The segments": 0, "What it hid": 60, "What I do not know": 50}
WANT = {"non-brand mobile": ("1509", "1224"), "non-brand desktop": ("774", "1327"),
        "brand mobile": ("823", "1461"), "brand desktop": ("409", "797")}


def test_sections(written):
    written("SEGMENTS.md", SECTIONS)


def test_finding_one_of_four_segments_fell(written):
    rows = {r.get("Segment", "").lower(): r for r in read_table(written("SEGMENTS.md", SECTIONS)["The segments"])}
    assert set(rows) == set(WANT), f"use these four rows: {sorted(WANT)}"
    for name, (before, after) in WANT.items():
        got = rows[name]
        assert (got["Before"].replace(",", ""), got["After"].replace(",", "")) == (before, after), name
    assert "18.9" in rows["non-brand mobile"]["Change"], "non-brand mobile fell by 18.9%"


def test_the_hidden_segment_is_named(written):
    text = written("SEGMENTS.md", SECTIONS)["What it hid"].lower()
    assert "non-brand" in text and "mobile" in text


def test_no_causes_yet(written):
    text = " ".join(written("SEGMENTS.md", SECTIONS).values()).lower()
    assert "because of the" not in text and "caused by" not in text, \
        "nothing here shows a cause. Week 11 is about testing one"

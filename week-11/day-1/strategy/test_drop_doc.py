import re

from seolab import read_table

SECTIONS = {"What changed": 60, "Five causes": 0, "First check": 50, "A CTR surprise": 40}
FIT = {"season": "explains some", "site": "strong", "reporting": "weak", "demand": "weak", "search update": "weak"}


def test_finding_the_season_is_only_part_of_the_drop(written):
    text = written("DROP.md", SECTIONS)["What changed"]
    for number in ("24.1%", "9.9%", "849", "64.1%"):
        assert number in text, f"this section needs {number}"
    assert "position" in text.lower() and "mobile" in text.lower()


def test_five_causes_are_compared(written):
    rows = {r.get("Cause", "").lower(): r for r in read_table(written("DROP.md", SECTIONS)["Five causes"])}
    assert set(rows) == set(FIT), "use each of the five causes once"
    for cause, row in rows.items():
        assert row["Fit"].lower() == FIT[cause], f"look at the dates and the group for {cause!r} again"
        assert all(len(row[name].split()) >= 8 for name in ("Evidence", "What would rule it out")), cause


def test_the_cause_is_not_claimed(written):
    text = written("DROP.md", SECTIONS)["First check"].lower()
    assert re.search(r"template|page|html|render", text)
    assert not re.search(r"\b(proves?|proven|definitely|certainly|caused by)\b", text), \
        "a date and a group can fit a cause, but they do not prove it"


def test_mix_changes_an_average(written):
    text = written("DROP.md", SECTIONS)["A CTR surprise"].lower()
    assert "guides" in text and re.search(r"lower|share|mix", text), "whose impressions are a smaller share now?"

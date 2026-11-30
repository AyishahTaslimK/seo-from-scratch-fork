from pathlib import Path

from seolab import load_csv, read_table
from seolab.check_page import FACTS

SECTIONS = {"Snake plant care": 25, "Plant gifts": 25, "What must not be published yet": 50}
IDS = {r["id"] for r in load_csv(str(Path(FACTS) / "business.csv"))}


def test_sections(written):
    written("BRIEFS.md", SECTIONS)


def test_the_reader_comes_first(written):
    parts = written("BRIEFS.md", SECTIONS)
    for name in ("Snake plant care", "Plant gifts"):
        before = parts[name].split("\n|", 1)[0]
        assert len(before.split()) >= 25, f"{name}: describe the reader before the table, in 25 words or more"


def test_questions_have_facts_or_say_none(written):
    parts = written("BRIEFS.md", SECTIONS)
    for name in ("Snake plant care", "Plant gifts"):
        rows = read_table(parts[name])
        assert len(rows) >= 5, f"{name} needs at least five questions"
        for row in rows:
            assert row["Question"].endswith("?"), f"write it as the reader's question: {row['Question']}"
            assert row["Fact"] == "none" or row["Fact"] in IDS, f"{row['Fact']!r} is not a fact id, or 'none'"
            assert row["Who can answer"], f"who can answer {row['Question']!r}?"
        assert any(r["Fact"] == "none" for r in rows), f"{name}: which answer do we not have yet?"

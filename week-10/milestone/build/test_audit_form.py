"""These tests check the form of your audit. Your instructor grades your findings on Friday
with a key that is not in this repo."""

from pathlib import Path

from seolab import load_csv, read_table

SECTIONS = {"In short": 40, "The first three": 0, "Left out on purpose": 20, "What this audit cannot tell us": 40}
CAUSES = {"blocked", "noindex", "broken page", "redirect loop", "redirect chain", "wrong redirect", "canonical",
          "duplicate title", "no links", "structured data"}


def findings():
    rows = load_csv(str(Path(__file__).parent / "FINDINGS.csv"))
    assert rows, "FINDINGS.csv is empty"
    return rows


def test_each_finding_is_complete():
    for row in findings():
        assert row["cause"] in CAUSES, f"{row['cause']!r} is not one of the ten causes"
        assert row["change"] and row["urls"], "each finding needs its change and at least one URL"
        for name in ("evidence", "owner", "fix", "check"):
            least = 1 if name == "owner" else 4
            assert len(row[name].split()) >= least, f"{row['change']} needs a better {name!r}"


def test_each_cause_is_one_finding():
    pairs = [(r["cause"], r["change"].lower().rstrip("/")) for r in findings()]
    assert len(pairs) == len(set(pairs)), "symptoms with the same cause and change are one finding"


def test_first_three(written):
    rows = read_table(written("AUDIT.md", SECTIONS)["The first three"])
    assert [r["Order"] for r in rows] == ["1", "2", "3"]
    assert len({r["Change"] for r in rows}) == 3 and {r["Change"] for r in rows} <= {r["change"] for r in findings()}
    for row in rows:
        assert all(len(row[name].split()) >= 8 for name in ("Why first", "How we will know it worked")), row["Change"]


def test_things_done_on_purpose(written):
    text = written("AUDIT.md", SECTIONS)["Left out on purpose"]
    assert sum(line.startswith("- ") for line in text.splitlines()) >= 2, "read OWNER_NOTES.md again"

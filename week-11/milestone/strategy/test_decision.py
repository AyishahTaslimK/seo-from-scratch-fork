import re
from datetime import date

from seolab import read_table

SECTIONS = {"In short": 60, "The decisions": 0, "What we know, and what we do not": 80,
            "What would change our mind": 50, "What we will not promise": 40}
NEEDS = {"drop": ("849", "2026-11-02"), "forecast": ("6,151", "6,892"), "test": ("-1%", "+12%")}


def test_each_decision_has_evidence_an_owner_and_a_date(written):
    rows = {r.get("Topic", "").lower(): r for r in read_table(written("DECISION.md", SECTIONS)["The decisions"])}
    assert set(rows) == set(NEEDS)
    for topic, row in rows.items():
        assert all(len(row[name].split()) >= 8 for name in ("Decision", "Evidence")), topic
        for fact in NEEDS[topic]:
            assert fact in row["Evidence"], f"the evidence for {topic!r} needs {fact}"
        assert row["Owner"] and date.fromisoformat(row["Next date"]) > date(2026, 11, 30), topic
    assert "run" in rows["test"]["Decision"].lower() and "again" in rows["test"]["Decision"].lower()
    assert not re.search(r"\bship\b", rows["test"]["Decision"].lower())


def test_the_memo_does_not_claim_too_much(written):
    parts = written("DECISION.md", SECTIONS)
    whole = " ".join(parts.values()).lower()
    assert not re.search(r"\b(proves?|proven|definitely|guaranteed)\b", whole), "show how sure we are instead"
    assert re.search(r"do not know|don't know|not yet know", parts["What we know, and what we do not"].lower())

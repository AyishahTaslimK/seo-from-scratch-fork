from collections import Counter
from pathlib import Path

from seolab import load_csv, read_table

SECTIONS = {"Our first five": 0, "Symptoms and causes": 50, "One score changed": 50, "Not faults, or not sure": 50}


def causes():
    rows = load_csv(str(Path(__file__).parent / "CAUSES.csv"))
    assert rows, "CAUSES.csv is empty"
    return rows


def test_finding_42_symptoms_have_25_causes(written):
    rows = causes()
    want = Counter((r["symptom"], r["change"]) for r in load_csv("week10/symptoms.csv"))
    assert len(rows) == len(want), "write each cause once"
    assert {(r["cause"], r["change"]): int(r["symptoms"]) for r in rows} == want
    text = written("ORDER.md", SECTIONS)["Symptoms and causes"]
    assert "42" in text and "25" in text


def test_first_five_are_scored_and_in_order(written):
    rows = read_table(written("ORDER.md", SECTIONS)["Our first five"])
    known = {(r["cause"], r["change"]) for r in causes()}
    assert len(rows) == 5 == len({(r["Cause"], r["Change"]) for r in rows}), "choose five different causes"
    scores = []
    for row in rows:
        assert (row["Cause"], row["Change"]) in known, f"{row['Change']} is not in CAUSES.csv"
        impact, confidence, effort = (int(row[name]) for name in ("Impact", "Confidence", "Effort"))
        assert {impact, confidence, effort} <= {1, 2, 3}
        assert abs(float(row["Score"]) - impact * confidence / effort) <= 0.051, f"check the score of {row['Change']}"
        assert len(row["Why"].split()) >= 10, f"what did you see for {row['Change']}?"
        scores.append(float(row["Score"]))
    assert scores == sorted(scores, reverse=True), "put the highest score first"


def test_uncertain_causes_have_a_question(written):
    text = written("ORDER.md", SECTIONS)["Not faults, or not sure"]
    assert text.count("?") >= 2, "write a question for the owner about each one"
    assert sum(c["change"].replace("https://quillfern.example", "") in text for c in causes()
               if len(c["change"].replace("https://quillfern.example", "")) > 1) >= 2, "name both changes"

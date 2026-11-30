import csv
from collections import Counter
from io import StringIO
from pathlib import Path

import pytest

from seolab import read_table
from seolab.repair_check import check

SECTIONS = {"The numbers": 0, "Which predictions were wrong": 40, "What did not change": 40,
            "What this does not prove": 60, "Still to do": 40}


SITE = Path(__file__).resolve().parent / "site"


def check_site():
    if not (SITE / "quillfern.example").is_dir():
        pytest.fail("Copy the site first:  python3 -m seolab.copy_site week-06/milestone/strategy/site")
    return check(SITE)


def test_finding_every_fault_is_fixed_and_no_guard_page_falls():
    result = check_site()
    assert result["problems"] == []
    counts = Counter(r["result"] for r in result["positions"])
    assert counts["up"] >= 10 and counts["down"] == 0


def test_changes_have_predictions_and_results(source):
    rows = list(csv.DictReader(StringIO(source("CHANGES.csv"))))
    assert len(rows) >= 10, "record at least ten changes"
    for row in rows:
        assert row["pages"].startswith("/") and len(row["change"].split()) >= 4, row
        assert len(row["prediction"].split()) >= 5 and len(row["result"].split()) >= 5, row["change"]


def test_results_match_your_site(written):
    parts, result = written("RESULTS.md", SECTIONS), check_site()
    counts = Counter(r["result"] for r in result["positions"])
    assert read_table(parts["The numbers"]) == [{
        "Up": str(counts["up"]), "Down": str(counts["down"]), "Same": str(counts["same"]),
        "Problems": str(len(result["problems"]))}]
    assert "google" in parts["What this does not prove"].lower()
    assert "/plants/calathea" in parts["Still to do"] and "/guides/ask" in parts["Still to do"]

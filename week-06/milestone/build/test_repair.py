import csv
import json
from collections import Counter
from io import StringIO
from pathlib import Path

import pytest
from bs4 import BeautifulSoup

from seolab import load_json, read_table
from seolab.copy_site import copy_site
from seolab.fakeweb import web2
from seolab.repair_check import check

Q = "https://quillfern.example"
SECTIONS = {"The numbers": 0, "Which predictions were wrong": 40, "What did not change": 40,
            "What this does not prove": 60, "Still to do": 40}


def contents(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in Path(folder).rglob("*") if p.is_file()}


def repaired(load, tmp_path):
    """(source, out, the student's module), with the repair done."""
    source, out, module = tmp_path / "source", tmp_path / "out", load("repair.py")
    copy_site(source)
    before = contents(source)
    module.repair(str(source), str(out))
    assert contents(source) == before, "never change the source"
    return source, out, module


def test_finding_every_fault_is_fixed_and_no_guard_page_falls(load, tmp_path):
    result = check(repaired(load, tmp_path)[1])
    assert result["problems"] == []
    counts = Counter(r["result"] for r in result["positions"])
    assert counts["up"] >= 10 and counts["down"] == 0


def test_running_it_again_changes_nothing(load, tmp_path):
    _, out, module = repaired(load, tmp_path)
    module.repair(out, tmp_path / "again")
    assert contents(tmp_path / "again") == contents(out)


def test_it_never_overwrites_a_folder(load, tmp_path):
    source, out, module = repaired(load, tmp_path)
    before = contents(out)
    with pytest.raises(FileExistsError):
        module.repair(source, out)
    assert contents(out) == before


def test_approved_wording_is_used_exactly(load, tmp_path):
    web, approved = web2(repaired(load, tmp_path)[1]), load_json("week6/approved.json")
    for path in {p for part in approved.values() if isinstance(part, dict) for p in part}:
        soup = BeautifulSoup(web.fetch(Q + path).text, "html.parser")
        now = {
            "titles": soup.title.get_text(), "headings": soup.h1.get_text(), "paragraphs": soup.main.p.get_text(),
            "descriptions": (soup.find("meta", attrs={"name": "description"}) or {}).get("content"),
            "alt": (soup.main.find("img") or {}).get("alt")}
        for part, text in now.items():
            assert approved[part].get(path, text) == text, f"{path}: use the approved wording ({part})"
    for path, text in approved["add"].items():
        assert web.fetch(Q + path).text.count(text) == 1, f"{path} should have this sentence once: {text}"


def test_command(load, tmp_path):
    copy_site(tmp_path / "source")
    assert load("repair.py").main([str(tmp_path / "source"), str(tmp_path / "out")]) == 0
    assert json.loads((tmp_path / "out/quillfern.example/_server.json").read_text())["status"]["/wholesale"] == 401


def test_changes_have_predictions_and_results(source):
    rows = list(csv.DictReader(StringIO(source("CHANGES.csv"))))
    assert len(rows) >= 10, "record at least ten changes"
    for row in rows:
        assert row["pages"].startswith("/") and len(row["change"].split()) >= 4, row
        assert len(row["prediction"].split()) >= 5 and len(row["result"].split()) >= 5, row["change"]


def test_results_match_your_repair(load, tmp_path, written):
    parts = written("RESULTS.md", SECTIONS)
    result = check(repaired(load, tmp_path)[1])
    counts = Counter(r["result"] for r in result["positions"])
    assert read_table(parts["The numbers"]) == [{
        "Up": str(counts["up"]), "Down": str(counts["down"]), "Same": str(counts["same"]),
        "Problems": str(len(result["problems"]))}]
    assert "google" in parts["What this does not prove"].lower()
    assert "/plants/calathea" in parts["Still to do"] and "/guides/ask" in parts["Still to do"]

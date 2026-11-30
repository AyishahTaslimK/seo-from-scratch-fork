import csv
import re
from io import StringIO

from seolab import load_csv

SECTIONS = {"What each source shows": 80, "What we were missing": 40, "The seasons": 60}
COLUMNS = {"competitors": "keyword", "search_console": "query", "suggestions": "suggestion", "volumes": "keyword"}


def tidy(text):
    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))


def sheet(source):
    rows = list(csv.DictReader(StringIO(source("keyword_sheet.csv"))))
    assert len({r["keyword"] for r in rows}) == len(rows) == 15, "use 15 different keywords"
    return rows


def test_keywords_are_clean(source):
    for row in sheet(source):
        assert row["keyword"] == tidy(row["keyword"]), f"clean up {row['keyword']!r}"


def test_sources(source):
    found = {name: {tidy(r[column]) for r in load_csv(f"keywords/{name}.csv")} for name, column in COLUMNS.items()}
    for row in sheet(source):
        want = " ".join(name for name in COLUMNS if row["keyword"] in found[name])
        assert row["sources"] == want, f"look for {row['keyword']!r} again: some rows use capitals or extra spaces"


def test_ranges(source):
    ranges = {tidy(r["keyword"]): (r["low"], r["high"]) for r in load_csv("keywords/volumes.csv")}
    for row in sheet(source):
        assert (row["low"], row["high"]) == ranges[row["keyword"]], f"give the range for {row['keyword']!r}"


def test_finding_search_console_cannot_show_new_searches(source):
    missing = [r for r in sheet(source) if "search_console" not in r["sources"].split()]
    assert len(missing) >= 5, "find at least five keywords that Search Console does not list"


def test_notes(written):
    text = written("SOURCES_NOTES.md", SECTIONS)["The seasons"].lower()
    assert "relative" in text or "compared" in text, "0 to 100 compares months with each other. It is not a count"

import csv
from io import StringIO

from seolab import read_table

Q = "https://quillfern.example"
SECTIONS = {"What is wrong now": 0, "One page at a time": 50, "Where each market lives": 80,
            "More than translation": 60}
TARGETS = {"en-GB": Q + "/plants/monstera", "en-US": Q + "/us/plants/monstera", "de": Q + "/de/plants/monstera",
           "x-default": Q + "/plants/monstera"}


def test_finding_every_page_needs_the_same_four_tags(source):
    rows = list(csv.DictReader(StringIO(source("hreflang_map.csv"))))
    pages = {TARGETS[code] for code in ("en-GB", "en-US", "de")}
    assert sorted((r["page"], r["code"], r["url"]) for r in rows) == sorted(
        (page, code, url) for page in pages for code, url in TARGETS.items()), \
        "use 12 rows, with each page listing itself, the other two pages and x-default"


def test_three_groups(written):
    rows = {r.get("Group"): r for r in read_table(written("MARKETS.md", SECTIONS)["What is wrong now"])}
    assert set(rows) == {"/plants/monstera", "/guides/watering", "/delivery"}
    for group, row in rows.items():
        assert len(row["Problem"].split()) >= 5 and len(row["Fix"].split()) >= 5, group
    assert "en-GB" in rows["/guides/watering"]["Fix"]


def test_explanations(written):
    parts = written("MARKETS.md", SECTIONS)
    text = parts["One page at a time"]
    assert "German" in text and "US" in text
    assert "subdomain" in parts["Where each market lives"].lower()

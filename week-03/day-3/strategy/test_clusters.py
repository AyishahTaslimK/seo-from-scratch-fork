import csv
from io import StringIO

from seolab import load_csv, load_json

SECTIONS = {"What I changed": 50, "What I nearly changed": 40, "What the draft cannot know": 50}


def rows(source):
    return {r["search"]: r for r in csv.DictReader(StringIO(source("clusters.csv")))}


def test_every_search_has_a_group(source):
    got = rows(source)
    assert set(got) == set(load_json("serps.json")), "keep all 69 searches"
    blank = [s for s, r in got.items() if not r["group"]]
    assert not blank, f"{len(blank)} searches have no group yet"
    for search, row in got.items():
        head = row["group"]
        assert head in got and got[head]["group"] == head, \
            f"{search!r} is in {head!r}, which is not the name of a search in that group"


def test_changes_have_reasons(source):
    changed = [r for r in rows(source).values() if r["group"] != r["draft"]]
    assert changed and all(r["group"] for r in changed), "fill in the groups, and find at least one to change"
    for row in changed:
        assert len(row["reason"].split()) >= 6, f"why did you move {row['search']!r}?"


def test_finding_a_person_gets_all_36_pairs_right(source):
    got = rows(source)
    for pair in load_csv("keywords/judged_pairs.csv"):
        joined = got[pair["a"]]["group"] == got[pair["b"]]["group"] != ""
        assert joined == (pair["same"] == "1"), f"look at {pair['a']!r} and {pair['b']!r} again"


def test_notes(written):
    assert "cats" in written("CLUSTER_NOTES.md", SECTIONS)["What the draft cannot know"].lower()

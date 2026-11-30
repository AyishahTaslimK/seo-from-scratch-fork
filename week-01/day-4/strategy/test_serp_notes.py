import re

from seolab import load_json, read_table

SECTIONS = {"The six pages": 0, "The page I would not chase": 50, "A live page": 60}
SEARCHES = ["monstera care", "buy houseplants online", "plant shop leeds", "low light houseplants", "monstera", "quillfern"]


def table(written):
    return {r.get("Search", "").lower(): r for r in read_table(written("SERP_NOTES.md", SECTIONS)["The six pages"])}


def test_sections(written):
    written("SERP_NOTES.md", SECTIONS)


def test_finding_what_sits_above_the_first_text_result(written):
    rows, serps = table(written), load_json("serps.json")
    for search in SEARCHES:
        kinds = [b["kind"] for b in serps[search]]
        assert search in rows, f"there is no row for '{search}'"
        assert rows[search]["Above"] == str(kinds.index("text")), f"count again for '{search}'"


def test_the_notes_say_something(written):
    rows = table(written)
    assert len(rows) == 6, "one row for each search"
    for search, row in rows.items():
        assert len(row["Searcher wants"].split()) >= 4 and len(row["Left to click"].split()) >= 6, \
            f"say more about '{search}'"


def test_live_page_has_its_date(written):
    assert re.search(r"20\d\d", written("SERP_NOTES.md", SECTIONS)["A live page"]), \
        "results pages change, so a note about one needs its date"

import re

from seolab import read_table
from seolab.recorded import PAGES

SECTIONS = {"The eight pages": 0, "Closed is not missing": 60, "The first one to fix": 60, "A phone in my hand": 40}
MISSING = {"/plants": {"links"}, "/plants/monstera": {"markup"}, "/shops/leeds": {"text", "links"}}


def test_finding_three_phone_pages_lose_something(written):
    rows = {r.get("Page"): r for r in read_table(written("PARITY.md", SECTIONS)["The eight pages"])}
    assert set(rows) == set(PAGES), "one row for each of the eight pages"
    for page, row in rows.items():
        got = {part.strip() for part in row["Missing on phones"].lower().split(",")}
        assert got == MISSING.get(page, {"nothing"}), f"compare mobile and desktop again: {page}"
        if page in MISSING:
            assert len(row["Who it affects"].split()) >= 4 and len(row["Fix"].split()) >= 4, page
        else:
            assert (row["Who it affects"].lower(), row["Fix"].lower()) == ("nobody", "none"), page


def test_explanations(written):
    parts = written("PARITY.md", SECTIONS)
    assert "show more" in parts["Closed is not missing"].lower() and "html" in parts["Closed is not missing"].lower()
    assert re.search(r"20\d\d|illustration", parts["A phone in my hand"]), "give the date you looked"

from seolab import read_table
from seolab.recorded import PAGES

SECTIONS = {"The eight pages": 0, "The noindex that may never go": 50, "Google can run scripts": 60,
            "How I would check a live page": 50}
RISK = {"/plant-finder": "content", "/plants": "content", "/plants/monstera": "canonical",
        "/plants/zz-plant": "noindex", "/": "none", "/delivery": "none", "/guides/watering": "none",
        "/shops/leeds": "none"}


def table(written):
    return {r.get("Page"): r for r in read_table(written("RENDERING.md", SECTIONS)["The eight pages"])}


def test_finding_four_pages_depend_on_a_script(written):
    rows = table(written)
    assert set(rows) == set(PAGES), "one row for each of the eight pages"
    wrong = [p for p, risk in RISK.items() if rows[p]["Risk"].lower() != risk]
    assert not wrong, f"compare raw and mobile again: {wrong}"


def test_changes_and_next_steps(written):
    for page, row in table(written).items():
        assert (row["Changes"].lower() == "nothing") == (row["Risk"].lower() == "none"), page
        assert row["Changes"].lower() == "nothing" or len(row["Changes"].split()) >= 4, page
        assert len(row["Next step"].split()) >= 4, page


def test_explanations(written):
    parts = written("RENDERING.md", SECTIONS)
    assert "render" in parts["The noindex that may never go"].lower()
    assert "inspection" in parts["How I would check a live page"].lower()

from seolab import load_csv, read_table

SECTIONS = {"Today": 0, "The new tree": 0, "The moves": 0, "What I did not link": 60}
MOVES = {"/plants/lanternleaf": "4", "/plants/moss-pole": "4", "/plants/cast-iron-plant": "3",
         "/plants/parlour-palm": "3", "/plants/page-3": "3", "/guides/humidity": "none"}


def test_both_trees_are_drawn(written):
    parts = written("SITE_TREE.md", SECTIONS)
    for name in ("Today", "The new tree"):
        assert "```text" in parts[name], f"draw '{name}' in a text code block"
        tree = parts[name].split("```text", 1)[1].split("```", 1)[0]
        missing = [p for p in (*MOVES, "/pots", "/guides", "/shops", "/delivery") if p not in tree]
        assert not missing, f"'{name}' does not show {missing}"


def test_finding_moves_bring_pages_within_two_clicks(written):
    rows = {r.get("Page"): r for r in read_table(written("SITE_TREE.md", SECTIONS)["The moves"])}
    assert set(MOVES) <= set(rows), "include all six pages"
    clicks = {r["page"]: r["clicks"] for r in load_csv("week6/structure.csv")}
    for page, now in MOVES.items():
        row = rows[page]
        assert row["Clicks now"] == now == clicks[page], f"{page}: check structure.csv"
        assert clicks.get(row["Link from"]) in ("0", "1"), \
            f"{page}: {row['Link from']} is not close enough to the home page"
        assert int(row["Clicks planned"]) == int(clicks[row["Link from"]]) + 1 <= 2, f"{page}: count the clicks again"
        assert len(row["Why"].split()) >= 6, f"{page}: say why"


def test_some_pages_stay_unlinked(written):
    text = written("SITE_TREE.md", SECTIONS)["What I did not link"]
    assert "/plants/monstera-xl" in text and "/plants/pothos-set" in text and "redirect" in text.lower()

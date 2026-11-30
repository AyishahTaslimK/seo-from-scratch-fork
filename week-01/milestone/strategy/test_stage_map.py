from seolab import read_table

SECTIONS = {"The map": 0, "What to fix first": 80, "What to leave alone": 40, "What I cannot tell": 40}
STAGES = {
    "/pots/self-watering": "crawl", "/guides/reviving-dry-plants": "crawl", "/plants/calathea": "crawl",
    "/winter-sale": "crawl", "/trade": "crawl", "/plants/peace-lily": "index", "/plants/gift-bundle": "index",
    "/pots?sort=price": "index", "/blog/best-easy-plants": "rank", "/shops/leeds": "click",
    "/plants/snake-plant": "none", "/guides/humidity": "none",
}


def table(written):
    return {r.get("Page"): r for r in read_table(written("STAGE_MAP.md", SECTIONS)["The map"])}


def test_sections(written):
    written("STAGE_MAP.md", SECTIONS)


def test_stages(written):
    rows = table(written)
    wrong = [p for p, stage in STAGES.items() if rows.get(p, {}).get("Stage", "").lower() != stage]
    assert not wrong, f"look again at {wrong}"
    assert len(rows) == 12, "only the twelve pages"


def test_evidence_and_verdicts(written):
    rows = table(written)
    assert rows, "the table is empty"
    for page, row in rows.items():
        assert len(row["Evidence"].split()) >= 4, f"{page}: what did you see?"
        assert row["Verdict"].lower() in ("fault", "intended", "working"), f"{page}: choose one of the three verdicts"
        assert (row["Verdict"].lower() == "working") == (STAGES.get(page) == "none"), \
            f"{page}: 'working' is for pages that no stage lost"


def test_something_is_intended(written):
    verdicts = {r["Verdict"].lower() for r in table(written).values()}
    assert "intended" in verdicts, "not every page outside the index is a mistake"

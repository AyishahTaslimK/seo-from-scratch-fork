from seolab import load_csv, read_table

SECTIONS = {"The pages": 0, "The first page I would fix": 50}
STAGES = {
    "/guides/winter-care": "crawl", "/guides/repotting": "crawl", "/plants/boston-fern": "crawl",
    "/spring-sale": "crawl", "/plants/zz-plant": "index", "/plants/fiddle-leaf-fig": "index",
    "/plants/string-of-pearls": "index", "/plants/aloe": "rank", "/guides/watering": "click",
    "/plants/monstera": "none",
}


def rows(written):
    return {r.get("Page"): r for r in read_table(written("STAGES.md", SECTIONS)["The pages"])}


def test_sections(written):
    written("STAGES.md", SECTIONS)


def test_every_page_is_there_once(written):
    table = read_table(written("STAGES.md", SECTIONS)["The pages"])
    expected = sorted(r["url"].replace("https://quillfern.example", "") for r in load_csv("week1/monday_pages.csv"))
    assert sorted(r.get("Page", "") for r in table) == expected, "one row for each of the ten pages"


def test_evidence(written):
    table = rows(written)
    assert table, "the table is empty"
    for page, row in table.items():
        assert len(row.get("Evidence", "").split()) >= 4, f"{page}: say what you saw, in four words or more"


def test_finding_the_first_stage_that_lost_each_page(written):
    table = rows(written)
    wrong = [p for p, stage in STAGES.items() if table.get(p, {}).get("Stage", "").lower() != stage]
    assert not wrong, f"look again at {wrong}. Check in order: found? blocked? status? indexed? position? clicks?"

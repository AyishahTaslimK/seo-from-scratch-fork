from seolab import load_json, read_table

SECTIONS = {"The six pages": 0, "Crawled or discovered": 70, "Two canonicals": 50, "The sitemap": 50,
            "A live test is not the index": 40}
SURE = {"/plants/orchid": "yes", "/guides/repotting": "yes", "/sale": "yes", "/journal/easy-care": "no",
        "/delivery/hull": "no", "/journal/how-we-pack": "no"}


def table(written):
    return {r.get("Page"): r for r in read_table(written("INDEXING_AUDIT.md", SECTIONS)["The six pages"])}


def test_reasons_are_copied_exactly(written):
    want = {i["page"]: i["reason"] for i in load_json("week5/inspections.json")}
    assert {p: r["Reason"] for p, r in table(written).items()} == want


def test_finding_only_three_causes_can_be_seen_on_the_page(written):
    rows = table(written)
    wrong = [p for p, sure in SURE.items() if rows.get(p, {}).get("Sure?", "").lower() != sure]
    assert not wrong, f"does the page itself show the cause, or are you guessing? {wrong}"
    for page, row in rows.items():
        assert len(row["Cause"].split()) >= 6 and len(row["Check"].split()) >= 6, page


def test_explanations(written):
    parts = written("INDEXING_AUDIT.md", SECTIONS)
    assert "best-easy-plants" in parts["Two canonicals"]
    assert "2026-11-29" in parts["The sitemap"]
    assert "canonical" in parts["A live test is not the index"].lower()

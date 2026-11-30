from seolab import load_csv, read_table

SECTIONS = {"Five sites": 0, "What the log says": 50, "Quillfern": 60, "The small site that was flagged": 50,
            "Two bad fixes": 50}
LEAVE = {"quillfern.example", "countyarchive.example"}


def test_decisions(written):
    rows = {r.get("Site"): r for r in read_table(written("CRAWL_BUDGET.md", SECTIONS)["Five sites"])}
    assert set(rows) == {s["site"] for s in load_csv("week10/crawl_sites.csv")}
    for site, row in rows.items():
        want = "leave it alone" if site in LEAVE else "look into it"
        assert row["Decision"].lower() == want, f"look at {site} again. Size is only one of the facts"
        assert len(row["Why"].split()) >= 8, site


def test_finding_the_names_hid_the_share(written):
    text = written("CRAWL_BUDGET.md", SECTIONS)["What the log says"]
    assert "13%" in text and "35%" in text


def test_quillfern_is_left_alone_with_a_reason_to_look_again(written):
    parts = written("CRAWL_BUDGET.md", SECTIONS)
    assert "leave" in parts["Quillfern"].lower() and "64" in parts["Quillfern"]
    assert "same" in parts["The small site that was flagged"].lower(), "read the note about its pages"
    assert "request" in parts["Two bad fixes"].lower(), "what does Googlebot still do to a noindex page?"

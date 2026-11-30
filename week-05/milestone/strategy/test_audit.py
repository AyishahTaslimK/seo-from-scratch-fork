from seolab import read_table

SECTIONS = {"In short": 40, "The causes": 0, "Why this order": 60, "Leave these alone": 50,
            "What I cannot know": 50}
MUST = {"/wholesale", "/trade", "/guides/repotting", "/plants/peace-lily", "/plants/calathea", "/plants/orchid",
        "/plants/venus", "/sale", "/winter-sale", "/plants/monstera-large", "/plants/fiddle-leaf-fig",
        "/pots/glazed", "/plants/page-2"}
TOGETHER = [("/guides/repotting", "/guides/reviving-dry-plants"), ("/winter-sale", "/winter-offers")]


def causes(written):
    rows = read_table(written("AUDIT.md", SECTIONS)["The causes"])
    assert len(rows) >= 10, "find at least ten causes"
    return rows


def test_priorities_and_details(written):
    rows = causes(written)
    assert [r["Priority"] for r in rows] == [str(n) for n in range(1, len(rows) + 1)]
    for row in rows:
        assert row["Owner"] in ("developer", "hosting", "content", "shop"), row["Owner"]
        for column in ("Cause", "Fix", "Check"):
            assert len(row[column].split()) >= 5, f"priority {row['Priority']}: say more in {column}"


def test_each_url_has_one_cause(written):
    urls = [u for r in causes(written) for u in r["URLs"].split()]
    assert len(urls) == len(set(urls)), "each URL should appear in only one row"
    assert MUST <= set(urls), f"not covered: {sorted(MUST - set(urls))}"


def test_finding_one_fix_is_one_row(written):
    rows = [set(r["URLs"].split()) for r in causes(written)]
    for pair in TOGETHER:
        assert any(set(pair) <= urls for urls in rows), f"one change fixes both of these: {pair}"


def test_private_pages_come_first(written):
    first = causes(written)[0]
    assert "/wholesale" in first["URLs"].split(), "confidential prices matter more than traffic"
    fix = first["Fix"].lower()
    assert "login" in fix or "sign" in fix or "password" in fix, "a noindex does not keep a page private"


def test_some_urls_are_left_alone(written):
    text = written("AUDIT.md", SECTIONS)["Leave these alone"]
    fine = ["/plants?sort=price", "/plants?sort=name", "/basket", "/guides/care-sheet", "/catalogue", "/offers"]
    assert sum(u in text for u in fine) >= 3, "not every URL that is not ready has a fault"

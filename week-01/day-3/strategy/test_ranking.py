from seolab import read_table

SECTIONS = {"Five results": 0, "What this cannot tell me": 50}


def table(written):
    rows = read_table(written("RANKING.md", SECTIONS)["Five results"])
    assert len(rows) == 5, "choose five results"
    return rows


def test_positions_are_real(written, bench):
    for row in table(written):
        assert str(bench.position(row["Search"], row["Page"])) == row["Position"], \
            f"{row['Page']} is not at position {row['Position']} for '{row['Search']}'"


def test_the_rule_gave_the_page_points(written, bench):
    for row in table(written):
        result = next((r for r in bench.search(row["Search"]) if r.url == row["Page"]), None)
        assert result and result.rules.get(row["Rule"], 0) > 0, f"{row['Rule']} gave {row['Page']} nothing"
        assert len(row["Why"].split()) >= 6, "say what the rule saw"


def test_variety(written):
    rows = table(written)
    assert len({r["Search"].lower() for r in rows}) >= 3, "use at least three different searches"
    assert len({r["Rule"] for r in rows}) >= 3, "use at least three different rules"


def test_limits(written):
    text = written("RANKING.md", SECTIONS)["What this cannot tell me"].lower()
    assert "invented" in text and "google" in text

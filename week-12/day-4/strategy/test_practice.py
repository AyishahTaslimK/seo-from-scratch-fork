"""Compare the two practice copies in seolab/data/week12/ by hand. The day README says how."""

from pathlib import Path

from seolab import load_csv

WANT = {"/bread": "delivered", "/visit": "delivered", "/orders": "not delivered", "/old-menu": "delivered",
        "/": "wrong starting point", "/cakes": "not fetched"}


def rows():
    found = {r["url"]: r for r in load_csv(str(Path(__file__).parent / "PRACTICE.csv"))}
    assert set(found) == set(WANT), "write one row for each planned change"
    return found


def test_each_result_is_checked():
    for planned in load_csv("week12/changes.csv"):
        row = rows()[planned["url"]]
        assert row["what"] == planned["what"]
        assert row["result"] == WANT[planned["url"]], f"look at {planned['url']} in both copies again"
        assert len(row["evidence"].split()) >= 5, f"say what you saw in both copies of {planned['url']}"


def test_finding_a_delivered_title_is_on_a_page_that_is_now_noindex():
    effects = {url: row["side_effect"].lower() for url, row in rows().items()}
    assert "noindex" in effects.pop("/bread"), "what else changed on this page?"
    assert set(effects.values()) == {"none"}, "write 'none' if nothing else changed, or if the page was not fetched"

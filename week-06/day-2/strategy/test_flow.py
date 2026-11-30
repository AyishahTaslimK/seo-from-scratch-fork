import pytest

from seolab import load_csv, read_table

SECTIONS = {"One round by hand": 40, "What the ranks show": 0, "Why the menu wins": 60,
            "What this cannot tell me": 60}
MENU = {"/", "/plants", "/guides", "/delivery", "/pots", "/shops"}


def test_one_round(load):
    ranks, links = {"a": 0.5, "b": 0.25, "c": 0.25}, {"a": ["b", "c"], "b": ["a"], "c": ["a"]}
    got = load("flow.py").one_round(ranks, links)
    assert got == pytest.approx({"a": 0.475, "b": 0.2625, "c": 0.2625})
    assert ranks == {"a": 0.5, "b": 0.25, "c": 0.25}, "do not change the old ranks"


def test_a_page_with_no_links_to_it_still_gets_its_first_share(load):
    got = load("flow.py").one_round({"a": 0.5, "b": 0.5}, {"a": ["b"], "b": ["b"]}, damping=0.5)
    assert got == pytest.approx({"a": 0.25, "b": 0.75})


def test_finding_the_home_page_settles_first(load):
    load("flow.py").one_round({"a": 1.0}, {"a": ["a"]})  # fails here first, if it is not written yet
    show = load("show_flow.py")
    ranks = show.settle(show.LINKS)
    assert sum(ranks.values()) == pytest.approx(1)
    assert sorted(ranks, key=ranks.get, reverse=True) == ["home", "plants", "fern", "guides", "care"]
    assert round(ranks["home"], 3) == 0.319


def test_table(written):
    rows = read_table(written("FLOW.md", SECTIONS)["What the ranks show"])
    data = {r["page"]: r for r in load_csv("week6/structure.csv")}
    assert len({r["Page"] for r in rows}) >= 6, "include at least six pages"
    for row in rows:
        want = data.get(row["Page"], {})
        assert (row["PageRank share"], row["Pages linking"]) == (want.get("pagerank_percent"), want.get("pages_linking")), \
            f"copy {row['Page']}'s numbers from structure.csv"
        assert len(row["What this suggests"].split()) >= 6, row["Page"]
    pages = {r["Page"] for r in rows}
    assert len(pages & MENU) >= 2
    assert sum(p.startswith("/plants/") for p in pages) >= 2 and sum(p.startswith("/guides/") for p in pages) >= 2


def test_limits(written):
    parts = written("FLOW.md", SECTIONS)
    assert "0.37" in parts["One round by hand"]
    assert "google" in parts["What this cannot tell me"].lower()

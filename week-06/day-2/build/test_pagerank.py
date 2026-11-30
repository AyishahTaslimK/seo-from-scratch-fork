import pytest

from seolab.graph import site_graph

PAGES = list("ABCD")
LINKS = [("A", "B"), ("A", "C"), ("B", "C"), ("C", "A"), ("D", "C")]


def test_outgoing(load):
    links = [("A", "B", "text"), ("A", "B", "again"), ("A", "A", "self"), ("A", "X", "away"), ("X", "B", "in")]
    assert load("pagerank.py").outgoing(["A", "B"], links) == {"A": {"B"}, "B": set()}


def test_one_round_by_hand(load):
    m = load("pagerank.py")
    assert m.as_printed(PAGES, LINKS, rounds=1) == pytest.approx({"A": 1.0, "B": 0.575, "C": 2.275, "D": 0.15})
    assert m.pagerank(PAGES, LINKS, rounds=1) == pytest.approx({"A": 0.25, "B": 0.14375, "C": 0.56875, "D": 0.0375})


def test_a_stuck_page_shares_its_rank_with_every_page(load):
    ranks = load("pagerank.py").pagerank(["A", "B"], [("A", "B")])
    assert sum(ranks.values()) == pytest.approx(1)
    assert ranks["B"] == pytest.approx(0.649, abs=0.001) and ranks["A"] == pytest.approx(0.351, abs=0.001)


def test_top(load):
    assert load("pagerank.py").top({"b": 0.4, "a": 0.4, "c": 0.2}, 2) == [("a", 0.4), ("b", 0.4)]


def test_finding_the_printed_formula_does_not_add_up_to_one(load, bench2):
    m = load("pagerank.py")
    assert sum(m.as_printed(PAGES, LINKS).values()) == pytest.approx(4), \
        "the paper says one. Its formula gives the number of pages, when no page is stuck"
    pages, links = site_graph(bench2, "quillfern.example")
    assert sum(m.as_printed(pages, links).values()) == pytest.approx(56)
    ranks = m.pagerank(pages, links)
    assert sum(ranks.values()) == pytest.approx(1)
    best = m.top(ranks, 6)
    assert {p.replace("https://quillfern.example", "") for p, _ in best} == {
        "/", "/plants", "/guides", "/delivery", "/pots", "/shops"}
    assert round(sum(rank for _, rank in best), 2) == 0.58, "six menu pages hold 58%, because every page links to them"
    order = [p for p, _ in m.top(ranks, len(pages))]
    assert order.index("https://quillfern.example/plants/lanternleaf") + 1 == 52

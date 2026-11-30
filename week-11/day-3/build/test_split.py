import pytest

from seolab import load_csv


def page(name, clicks, template="a", planned="no"):
    return {"page": name, "template": template, "clicks": str(clicks), "planned_change": planned}


def test_eligible(load):
    pages = [page("/a", 40), page("/b", 39), page("/c", 900, planned="yes")]
    assert [p["page"] for p in load("split.py").eligible(pages)] == ["/a"]


def test_pairs_match_template_then_clicks(load):
    pages = [page("/1", 9), page("/2", 100), page("/3", 95, "b"), page("/4", 10), page("/5", 100), page("/6", 5, "b"),
             page("/7", 8)]
    pairs = load("split.py").make_pairs(pages)
    assert [(a["page"], b["page"]) for a, b in pairs] == [("/2", "/5"), ("/4", "/1"), ("/3", "/6")], \
        "sort clicks as numbers, and leave out /7"


def test_chance_chooses_in_every_pair(load):
    m = load("split.py")
    pairs = [(page(f"/{n}a", 10), page(f"/{n}b", 10)) for n in range(40)]
    rows = m.assign(pairs, 1)
    assert rows == m.assign(pairs, 1) and rows != m.assign(pairs, 2), "a seed must always give the same groups"
    tests = [r["page"] for r in rows if r["group"] == "test"]
    assert sorted(r["pair"] for r in rows if r["group"] == "control") == list(range(1, 41)) == sorted(
        r["pair"] for r in rows if r["group"] == "test")
    assert 8 < sum(t.endswith("a") for t in tests) < 32, "make a new random choice for each pair"
    assert all(r["clicks"] == 10 for r in rows)


def test_random_groups_do_not_change_the_list(load):
    pages = [page(f"/{n}", n) for n in range(9)]
    copy = list(pages)
    rows = load("split.py").assign_at_random(pages, 3)
    assert pages == copy, "shuffle a copy"
    assert [r["group"] for r in rows] == ["test"] * 4 + ["control"] * 4 and len({r["page"] for r in rows}) == 8


def test_imbalance(load):
    m = load("split.py")
    rows = [{"group": "test", "clicks": 80}, {"group": "control", "clicks": 60}, {"group": "control", "clicks": 40}]
    assert m.imbalance(rows) == pytest.approx(20)
    found = m.typical_worst(lambda data, seed: [{"group": "test", "clicks": 100 + seed}, {"group": "control", "clicks": 100}],
                            None, runs=100)
    assert found == 94.0, "seeds start at 0, so the 95th of 100 is seed 94"


def test_finding_pairs_make_the_groups_much_more_alike(load):
    m, pages = load("split.py"), load_csv("week11/pages.csv")
    ready = m.eligible(pages)
    pairs = m.make_pairs(ready)
    assert (len(pages), len(ready), len(pairs)) == (80, 70, 35)
    paired, unpaired = m.typical_worst(m.assign, pairs), m.typical_worst(m.assign_at_random, ready)
    assert 13 <= paired <= 20 and 75 <= unpaired <= 110, "with the reference code, these are 16.4% and 91.9%"

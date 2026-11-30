from collections import Counter

from seolab import load_json


def page(*types, extra=()):
    return [{"kind": k} for k in extra] + [{"kind": "text", "url": str(i), "page": t} for i, t in enumerate(types)]


def test_counts_only_text_results(load):
    got = load("intent.py").intent_counts(page("guide", "forum", "product", extra=["ad", "products"]))
    assert got == {"learn": 2, "buy": 1}


def test_clear_and_mixed(load):
    label = load("intent.py").label
    assert label(page(*["guide"] * 7, *["product"] * 3)) == "learn"
    assert label(page(*["guide"] * 6, *["product"] * 4)) == "mixed", "6 of 10 is not a clear answer"
    assert label(page(*["guide"] * 6, *["product"] * 4), clear=6) == "learn"


def test_local_comes_first_then_home(load):
    label = load("intent.py").label
    assert label(page("home", *["guide"] * 9, extra=["local"])) == "visit"
    assert label(page("home", *["guide"] * 9)) == "go"
    assert label(page("guide", "home", *["guide"] * 8)) == "learn", "only the first text result counts for 'go'"
    assert label([]) == "mixed"


def test_finding_five_searches_are_mixed(load):
    label, serps = load("intent.py").label, load_json("serps.json")
    labels = {search: label(blocks) for search, blocks in serps.items()}
    assert Counter(labels.values()) == {"learn": 35, "buy": 20, "visit": 6, "mixed": 5, "go": 3}
    assert sorted(s for s, i in labels.items() if i == "mixed") == [
        "easy houseplants for beginners", "low maintenance indoor plants", "monstera", "plant gifts", "snake plant"], \
        "one label would be wrong for about half of the people making these searches"

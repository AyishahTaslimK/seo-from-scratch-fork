import re

import pytest

from seolab import load_csv, load_json


def in_volume_order():
    high = {" ".join(re.findall(r"[a-z0-9]+", r["keyword"].lower())): int(r["high"])
            for r in load_csv("keywords/volumes.csv")}
    return sorted(high, key=lambda k: (-high[k], k))


class TestSimilarity:
    def test_shared_results_compares_whole_urls(self, load):
        def serp(*urls):
            return [{"kind": "ad"}] + [{"kind": "text", "url": u, "page": "guide"} for u in urls]

        serps = {"a": serp("https://x.example/1", "https://y.example/"),
                 "b": serp("https://x.example/2", "https://y.example/")}
        assert load("cluster.py").shared_results(serps, "a", "b") == 1, "two pages on one site are different results"

    def test_word_overlap(self, load):
        overlap = load("cluster.py").word_overlap
        assert overlap("plant pots", "Plant pot with drainage") == pytest.approx(2 / 3)
        assert overlap("how to", "what is") == 0.0


class TestCluster:
    def test_a_group_does_not_drift_away_from_its_head(self, load):
        links = {frozenset("ab"): 5, frozenset("bc"): 5}
        groups = load("cluster.py").cluster(["a", "b", "c"], lambda x, y: links.get(frozenset((x, y)), 0), 4)
        assert groups == {"a": "a", "b": "a", "c": "c"}, "c is like b, but it has nothing in common with a"

    def test_earlier_head_wins_a_tie(self, load):
        scores = {frozenset("ac"): 4, frozenset("bc"): 4}
        groups = load("cluster.py").cluster(["a", "b", "c"], lambda x, y: scores.get(frozenset((x, y)), 0), 4)
        assert groups["c"] == "a"


def test_score(load):
    pairs = [{"a": "x", "b": "y", "same": "1"}, {"a": "x", "b": "z", "same": "0"}, {"a": "y", "b": "w", "same": "1"}]
    assert load("cluster.py").score({"x": "x", "y": "x", "z": "x", "w": "w"}, pairs) == {
        "joined_right": 1, "joined_wrong": 1, "missed": 1}


def test_finding_shared_results_beat_shared_words_here(load):
    m = load("cluster.py")
    serps, pairs, order = load_json("serps.json"), load_csv("keywords/judged_pairs.csv"), in_volume_order()
    by_words = m.cluster(order, m.word_overlap, 0.4)
    by_results = m.cluster(order, lambda a, b: m.shared_results(serps, a, b), 4)
    assert m.score(by_words, pairs) == {"joined_right": 4, "joined_wrong": 7, "missed": 14}, \
        "shared words join Leeds to Bristol, and miss that 'unkillable' means 'easy'"
    assert m.score(by_results, pairs) == {"joined_right": 17, "joined_wrong": 0, "missed": 1}
    assert (len(set(by_words.values())), len(set(by_results.values()))) == (36, 21)

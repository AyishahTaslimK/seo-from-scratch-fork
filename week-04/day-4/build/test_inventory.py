from datetime import date

import pytest

Q = "https://quillfern.example"


def test_main_text(load):
    assert load("inventory.py").main_text("<nav>Menu</nav><main><h1>A</h1><p>b</p></main>") == "A b"


def test_updated(load):
    m = load("inventory.py")
    assert m.updated('<time>soon</time><time datetime="2023-11-20">x</time>') == date(2023, 11, 20)
    assert m.updated("<p>2023</p>") is None


def test_empty_alt_text_is_not_missing(load):
    assert load("inventory.py").images('<img><img alt=""><img alt=" "><img alt="A fern">') == {
        "total": 4, "missing": 1, "empty": 2}


def test_overlap(load):
    overlap = load("inventory.py").overlap
    assert overlap("a b c d", "A B C e") == pytest.approx(1 / 3)
    assert overlap("a b", "a b") == 0.0, "two words are too few to make a shingle"


def test_similar_pairs_order(load):
    texts = {"c": "x y z w", "a": "x y z w", "b": "x y z q"}
    pairs = load("inventory.py").similar_pairs(texts, minimum=0.3)
    assert [(a, b) for a, b, _ in pairs] == [("a", "c"), ("a", "b"), ("b", "c")]


def test_finding_the_score_barely_notices_the_city_pages(load, bench2):
    m = load("inventory.py")
    html = {u: bench2.web.fetch(u).text for u in bench2.docs if u.startswith(Q)}
    texts = {u: m.main_text(h) for u, h in html.items()}
    pairs = m.similar_pairs(texts)
    assert pairs[0][:2] == (Q + "/blog/best-easy-plants", Q + "/journal/easy-care") and round(pairs[0][2], 2) == 0.87
    cities = pairs[1:]
    assert len(cities) == 15 and all("/delivery/" in a and "/delivery/" in b for a, b, _ in cities)
    assert {round(s, 2) for *_, s in cities} == {0.37}, "six pages with only the city changed, and all score 0.37"
    ordinary = m.overlap(texts[Q + "/plants/rubber-plant"], texts[Q + "/plants/spider-plant"])
    assert round(ordinary, 2) == 0.33, "two ordinary product pages score nearly as much"
    assert sum(m.images(h)["missing"] for h in html.values()) == 1
    assert {u.replace(Q, ""): m.updated(h).year for u, h in html.items() if m.updated(h)} == {
        "/journal/christmas-2023": 2023, "/journal/bristol-opening": 2022, "/journal/how-we-pack": 2026}, \
        "the oldest page is still true. The Christmas page is newer, and it is out of date"

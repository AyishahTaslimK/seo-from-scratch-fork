from collections import Counter

from seolab import load_json

PAGE = [{"kind": "ad"}, {"kind": "products"}, {"kind": "text", "url": "a", "page": "guide"},
        {"kind": "questions"}, {"kind": "text", "url": "b", "page": "guide"}]


def test_above_first_text(load):
    m = load("serp.py")
    assert m.above_first_text(PAGE) == ["ad", "products"]
    assert m.above_first_text([{"kind": "local"}]) == ["local"]
    assert m.above_first_text([]) == []


def test_text_position(load):
    m = load("serp.py")
    assert m.text_position(PAGE, "b") == (2, 5), "second text result, fifth thing on the page"
    assert m.text_position(PAGE, "c") is None


def test_kind_counts_counts_pages_not_blocks(load):
    counts = load("serp.py").kind_counts({"x": PAGE, "y": [{"kind": "ad"}, {"kind": "ad"}]})
    assert list(counts.items()) == [("ad", 2), ("products", 1), ("questions", 1), ("text", 1)]


def test_finding_the_first_text_result_is_rarely_at_the_top(load):
    m, serps = load("serp.py"), load_json("serps.json")
    assert m.kind_counts(serps) == {"text": 69, "ai_answer": 32, "questions": 30, "ad": 23, "products": 23,
                                    "images": 10, "local": 6}
    assert Counter(len(m.above_first_text(b)) for b in serps.values()) == {1: 36, 2: 21, 0: 10, 3: 2}, \
        "on 59 of these 69 invented pages, something sits above the first text result"

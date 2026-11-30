from collections import Counter


def html(title="", h1=(), description=None):
    meta = f'<meta name="description" content="{description}">' if description is not None else ""
    return f"<head><title>{title}</title>{meta}</head><body>{''.join(f'<h1>{h}</h1>' for h in h1)}</body>"


def test_read(load):
    m = load("onpage.py")
    assert m.read(html(" Pots ", ["Our pots"], " Clay pots. ")) == {
        "title": "Pots", "h1": ["Our pots"], "description": "Clay pots."}
    assert m.read("<p>nothing</p>") == {"title": "", "h1": [], "description": ""}


def test_good_pages_are_left_out(load):
    assert load("onpage.py").check({"a": html("Fern | Quillfern", ["Ferns"], "About ferns.")}) == {}


def test_duplicates_ignore_case(load):
    got = load("onpage.py").check({"a": html("Pots", ["Pots"], "Clay."), "b": html("POTS", ["Pots"], "CLAY.")})
    assert got == {u: ["duplicate title", "duplicate description"] for u in "ab"}


def test_empty_is_missing_not_duplicate(load):
    got = load("onpage.py").check({"a": html(), "b": html()})
    assert got == {u: ["no title", "0 h1 headings", "no description"] for u in "ab"}


def test_the_brand_does_not_count_as_a_shared_word(load):
    got = load("onpage.py").check({"a": html("Store 2 | Quillfern", ["Quillfern in Leeds", "Hours"], "Open daily.")})
    assert got == {"a": ["title and h1 share no words", "2 h1 headings"]}


def test_finding_18_of_42_indexed_pages_need_a_look(load, bench2):
    pages = {u: bench2.web.fetch(u).text for u in bench2.docs if u.startswith("https://quillfern.example")}
    found = load("onpage.py").check(pages)
    assert (len(pages), len(found)) == (42, 18)
    assert Counter(p for problems in found.values() for p in problems) == {
        "no description": 18, "title and h1 share no words": 5, "duplicate title": 3}, \
        "five titles say nothing about their page. A missing description matters less"

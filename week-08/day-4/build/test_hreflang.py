import pytest

from seolab import load_json

Q = "https://quillfern.example"
A, B = "https://t.example/a", "https://t.example/b"


@pytest.mark.parametrize("code,want", [
    ("en", None), ("EN-gb", None), ("x-default", None), ("X-Default", None), ("uk", None),
    ("en-UK", "unknown region"), ("GB", "unknown language"), ("xx-GB", "unknown language"), ("en-", "unknown region")])
def test_codes(load, code, want):
    assert load("hreflang.py").code_problem(code) == want


class TestPage:
    def test_good(self, load):
        page = {"canonical": A, "alternates": [["en", A], ["de", B], ["x-default", A]]}
        assert load("hreflang.py").page_problems(A, page) == []

    def test_every_problem(self, load):
        page = {"canonical": B, "alternates": [["en-UK", "//t.example/b"], ["DE", B], ["de", "/x"], ["x-default", A]]}
        assert load("hreflang.py").page_problems(A, page) == [
            "en-UK: unknown region", "en-UK: not a full URL", "de: not a full URL", "does not list itself",
            "uses a code twice", "has a different canonical"], "x-default does not say which language this page is in"


def test_pairs(load):
    pages = {B: {"canonical": B, "alternates": [["de", B]]},
             A: {"canonical": A, "alternates": [["en", A], ["fr", "https://t.example/c"], ["de", B], ["x-default", B]]}}
    assert load("hreflang.py").pair_problems(pages) == [
        (A, B, "no return link"), (A, "https://t.example/c", "not in our list")], "give each pair only once"


def test_finding_every_page_looks_right_until_you_check_the_pairs(load):
    m, pages = load("hreflang.py"), load_json("week8/hreflang.json")
    monstera = {u: p for u, p in pages.items() if u.endswith("/plants/monstera")}
    assert len(pages) == 12 and len(monstera) == 3
    assert all(m.page_problems(u, p) == [] for u, p in monstera.items()), "on its own, each page looks right"
    assert m.pair_problems(monstera) == [
        (Q + "/us/plants/monstera", Q + "/de/plants/monstera", "no return link")], \
        "the US page points to the German page, and the German page does not point back"
    assert {u.replace(Q, ""): m.page_problems(u, p) for u, p in pages.items() if m.page_problems(u, p)} == {
        "/guides/watering": ["en-UK: unknown region"], "/us/guides/watering": ["en-UK: unknown region"],
        "/de/guides/watering": ["en-UK: unknown region"],
        "/us/delivery": ["de: not a full URL", "does not list itself", "has a different canonical"]}
    assert len(m.pair_problems(pages)) == 3

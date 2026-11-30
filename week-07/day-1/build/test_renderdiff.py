import pytest

from seolab.recorded import PAGES, load as recorded

Q = "https://quillfern.example"
U = "https://t.example/a"


def page(main="", head=""):
    return f"<head>{head}</head><nav><a href='/menu'>menu</a></nav><main>{main}</main>"


def test_read_uses_the_main_part(load):
    html = page("<p>Clay pots</p><a href='b'>Pots</a><a>none</a><a href='/c' onclick='x()'>C</a>"
                "<span onclick='x()'>D</span>",
                '<meta name="robots" content="NOINDEX"><link rel="canonical" href="/a">')
    assert load("renderdiff.py").read(html, U) == {
        "noindex": True, "canonical": U, "words": {"clay", "pot", "none", "c", "d"},
        "links": {"https://t.example/b", "https://t.example/c"}, "scripts": 1}
    assert load("renderdiff.py").read("<p>Pots</p>", U) == {
        "noindex": False, "canonical": None, "words": {"pot"}, "links": set(), "scripts": 0}


def test_missing_share(load):
    share = load("renderdiff.py").missing_share
    assert share({"words": {"one", "extra"}}, {"words": {"one", "two", "three", "four"}}) == 0.75
    assert share({"words": {"one"}}, {"words": set()}) == 0.0


@pytest.mark.parametrize("raw,rendered,want", [
    (page("one"), page("one"), []),
    (page(head='<meta name="robots" content="noindex">'), page(), ["a script removes noindex"]),
    (page(), page(head='<meta name="robots" content="noindex">'), ["a script adds noindex"]),
    (page(head='<link rel="canonical" href="/a">'), page(head='<link rel="canonical" href="/b">'),
     ["a script changes the canonical"]),
    (page("one"), page("one two"), ["most text needs a script"]),
    (page("one two three"), page("one two three four"), []),
    (page("pots"), page('<a href="/pots">pots</a>'), ["links need a script"]),
    (page("<b>pots</b>"), page('<b onclick="go()">pots</b>'), ["some choices are not links"]),
])
def test_each_risk(load, raw, rendered, want):
    assert load("renderdiff.py").risks(raw, rendered, U) == want


def test_finding_four_of_eight_pages_depend_on_a_script(load):
    m = load("renderdiff.py")
    found = {p: m.risks(recorded(p, "raw"), recorded(p, "mobile"), Q + p) for p in PAGES}
    assert {p: r for p, r in found.items() if r} == {
        "/plant-finder": ["most text needs a script", "some choices are not links"],
        "/plants": ["most text needs a script", "links need a script"],
        "/plants/monstera": ["a script changes the canonical"],
        "/plants/zz-plant": ["a script removes noindex"]}, \
        "Google may never run the script that takes the ZZ plant's noindex away"

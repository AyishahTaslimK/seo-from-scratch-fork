from bs4 import BeautifulSoup

from seolab.graph import site_graph

Q = "https://quillfern.example"


def test_anchor_text_uses_the_first_thing_that_has_words(load):
    m = load("anchors.py")

    def text(html):
        return m.anchor_text(BeautifulSoup(html, "html.parser").a)

    assert text('<a title="t"><img alt="Fern"> Our fern </a>') == "Our fern"
    assert text('<a title="t"><img alt="Fern"><img alt="Pot"></a>') == "Fern Pot"
    assert text('<a title=" Our pots "><img alt=""></a>') == "Our pots"
    assert text("<a></a>") == ""


def test_links_and_scripts(load):
    html = ('<a href="/a" onclick="track()">A</a><a href="JavaScript:go()">B</a>'
            '<span onclick="go()">C</span><a onclick="go()">D</a><a>E</a><button>F</button>')
    assert load("anchors.py").read_links(html, "https://t.example/x") == {
        "links": [("https://t.example/a", "A")], "scripts": 3}


def test_check(load):
    pages = {"https://t.example/b": '<a href="/x">Read More</a>',
             "https://t.example/a": '<span onclick="x()">Pots</span><a href="/y"></a><a href="/z">Ferns</a>'}
    assert load("anchors.py").check(pages) == [
        ("https://t.example/a", "https://t.example/y", "empty"), ("https://t.example/a", None, "script"),
        ("https://t.example/b", "https://t.example/x", "generic")]


def test_same_text(load):
    links = [("a", "y", "More "), ("b", "x", "more"), ("c", "z", "Pots"), ("d", "z", "pots"), ("e", "q", ""),
             ("f", "r", " ")]
    assert load("anchors.py").same_text(links) == {"more": ["x", "y"]}


def test_finding_six_links_need_a_look_and_two_texts_lead_to_two_pages(load, bench2):
    m = load("anchors.py")
    pages, links = site_graph(bench2, "quillfern.example")
    found = m.check({url: bench2.web.fetch(url).text for url in pages})
    short = [(a.replace(Q, ""), b and b.replace(Q, ""), problem) for a, b, problem in found]
    assert short == [("/", "/guides/watering", "generic"), ("/", "/journal", "generic"), ("/", "/shops", "empty"),
                     ("/", None, "script"), ("/guides", "/guides/monstera-care", "generic"),
                     ("/plants", "/plants/aloe", "generic")]
    assert list(m.same_text(links)) == ["more plants", "read more"], \
        "'Read more' leads to watering and to monstera care. 'More plants' is not in GENERIC, so only this finds it"

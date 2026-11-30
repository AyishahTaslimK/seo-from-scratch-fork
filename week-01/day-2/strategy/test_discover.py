SECTIONS = {"What the lists say": 50, "Why each one is missing": 60, "What I would change": 40}


def test_only_in_first(load):
    first = ["b", "a", "b", "c"]
    assert load("discover.py").only_in_first(first, ["c"]) == ["a", "b"]
    assert first == ["b", "a", "b", "c"], "do not change the list you were given"


def test_in_neither(load):
    assert load("discover.py").in_neither(["d", "a", "b", "c"], ["a"], ["b"]) == ["c", "d"]


def test_finding_one_page_is_only_in_the_sitemap_and_three_are_nowhere(load):
    m = load("discover.py")
    m.only_in_first([], [])  # fail here first, if it is not written yet
    owned, linked, sitemap = load("show_lists.py").lists()
    short = lambda urls: [u.replace("https://quillfern.example", "") for u in urls]
    assert short(m.only_in_first(sitemap, linked)) == ["/guides/humidity", "/sale"], \
        "one is a page with no links to it; the other is a redirect that does not belong in a sitemap"
    assert short(m.in_neither(owned, linked, sitemap)) == ["/guides/winter-care", "/pots/self-watering", "/trade"]


def test_orphans(written):
    parts = written("ORPHANS.md", SECTIONS)
    for page in ("/guides/humidity", "/guides/winter-care", "/pots/self-watering", "/trade"):
        assert page in parts["What the lists say"] and page in parts["Why each one is missing"], f"explain {page}"
    assert "windowsill" in parts["Why each one is missing"].lower(), \
        "a link on another site led to /trade. Which site?"

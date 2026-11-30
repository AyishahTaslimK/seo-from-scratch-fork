import pytest

from seolab import load_csv


def target(path="/a", status="200", location="", replacement=""):
    return {"path": path, "status": status, "location": location, "replacement": replacement}


def link(site, path, rel="", status="live", n=0):
    return {"source": f"https://{site}.example/{n}", "target": f"https://q.example{path}", "anchor": "x", "rel": rel,
            "first_seen": "2026-01-01", "status": status}


def reclaim(load):
    load("backlinks.py")
    return load("reclaim.py")


@pytest.mark.parametrize("item,want", [
    (target(), "working"),
    (target(status="429"), "fix the server"),
    (target(status="503", replacement="/b"), "fix the server"),
    (target(status="301", location="/", replacement="/b"), "fix the redirect"),
    (target(status="308", location="/b", replacement="/b"), "working"),
    (target(status="302", location="/b"), "working"),
    (target(status="404", replacement="/b"), "add a redirect"),
    (target(status="410"), "ask a person"),
])
def test_action(load, item, want):
    assert reclaim(load).action(item) == want


def test_sites_are_counted_and_not_links(load):
    links = [link("a", "/gone", n=1), link("a", "/gone", n=2), link("b", "/gone", "ugc"), link("a", "/gone?x=1", n=3),
             link("c", "/gone", status="lost"), link("c", "/fine"), link("c", "/unknown"), link("d", "/also")]
    targets = [target("/fine"), target("/gone", "404"), target("/also", "404", replacement="/fine")]
    assert reclaim(load).opportunities(links, targets) == [
        {"path": "/gone", "action": "ask a person", "sites": 2, "followed_sites": 1},
        {"path": "/also", "action": "add a redirect", "sites": 1, "followed_sites": 1}]


def test_a_domain_alone_means_the_home_page(load):
    got = reclaim(load).opportunities([link("a", "")], [target("/", "503")])
    assert got == [{"path": "/", "action": "fix the server", "sites": 1, "followed_sites": 1}]


def test_finding_three_sites_link_to_a_page_that_nothing_replaces(load):
    got = reclaim(load).opportunities(load_csv("week9/backlinks.csv"), load_csv("week9/targets.csv"))
    assert [(r["path"], r["action"], r["sites"], r["followed_sites"]) for r in got] == [
        ("/guides/watering-chart", "ask a person", 3, 3), ("/old-leeds-shop", "add a redirect", 1, 1),
        ("/plants/calathea", "fix the server", 1, 1), ("/pots/blue", "fix the redirect", 1, 1),
        ("/winter-show", "ask a person", 1, 0)], \
        "the chart is what people found useful. A redirect to the home page would not replace it"

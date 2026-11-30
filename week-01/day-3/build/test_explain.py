import pytest

BASE = {"found_by": ["link"], "blocked": False, "status": 200, "location": None, "hops": 0,
        "noindex": None, "duplicate_of": None, "indexed": True}


@pytest.mark.parametrize("change,position,want", [
    ({"found_by": [], "status": None, "indexed": False}, None, ("crawl", "not found")),
    ({"blocked": True, "status": None, "indexed": False}, None, ("crawl", "blocked by robots.txt")),
    ({"status": 302, "location": "/x", "hops": -1, "indexed": False}, None, ("crawl", "redirect loop")),
    ({"status": 301, "location": "/x", "hops": 2, "indexed": False}, None, ("crawl", "redirect")),
    ({"status": 503, "indexed": False}, None, ("crawl", "status 503")),
    ({"noindex": "header", "indexed": False}, None, ("index", "noindex (header)")),
    ({"duplicate_of": "/y", "indexed": False}, None, ("index", "duplicate")),
    ({"indexed": False}, None, ("index", "too little text")),
    ({}, None, ("rank", "not in the top 10")),
    ({}, 3, ("none", "working")),
])
def test_each_reason(load, change, position, want):
    assert load("explain.py").diagnose({**BASE, **change}, position) == want


def test_the_first_fault_wins(load):
    both = {**BASE, "noindex": "meta", "duplicate_of": "/y", "indexed": False}
    assert load("explain.py").diagnose(both, None) == ("index", "noindex (meta)"), \
        "fixing the second fault first would change nothing"


def test_click_limits(load):
    diagnose = load("explain.py").diagnose
    assert diagnose(BASE, 3, 1000, 9) == ("click", "shown but rarely clicked")
    assert diagnose(BASE, 3, 1000, 10) == ("none", "working"), "exactly 1% is not below 1%"
    assert diagnose(BASE, 3, 99, 0) == ("none", "working"), "under 100 impressions is too few to judge"


def test_finding_11_of_37_pages_never_reach_ranking(load, bench):
    counts = load("explain.py").count_stages(bench, bench.web.files("quillfern.example"))
    assert counts == {"crawl": 6, "index": 5, "indexed": 26}, \
        "6 pages are lost before they are read and 5 more before ranking begins"

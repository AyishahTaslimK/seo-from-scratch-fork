import json

import pytest

from seolab import DATA, load_csv
from seolab.fakeweb import FakeWeb

PRACTICE = DATA / "week12"
NAMES = ["status", "redirect", "title", "description", "h1", "canonical", "robots"]
SAME = dict.fromkeys(NAMES, "x")


def delivery(load):
    load("directives.py")
    return load("delivery.py")


def change(what="title", was="x", now="y", url="/a"):
    return {"url": url, "what": what, "was": was, "now": now}


def test_signals(load, tmp_path):
    root = tmp_path / "a.example"
    root.mkdir()
    (root / "a.html").write_text('<title> A  </title><meta name="description" content=" About "><h1>One</h1><h1>Two</h1>'
                                 '<link rel="canonical" href="/b"><meta name="robots" content="nofollow">')
    (root / "b.html").write_text("")
    (root / "_server.json").write_text(json.dumps({
        "headers": {"/a": {"x-robots-tag": "noindex"}}, "redirects": {"/old": [301, "/a"]}, "fetched": ["/a"]}))
    signals, web = delivery(load).signals, FakeWeb(tmp_path)
    assert signals(web, "https://a.example/a") == {
        "status": "200", "redirect": "", "title": "A", "description": "About", "h1": "One | Two",
        "canonical": "https://a.example/b", "robots": "nofollow, noindex"}, "read the robots rules from the HTML and the header"
    assert signals(web, "https://a.example/b") == {**dict.fromkeys(NAMES, ""), "status": "200"}
    moved = signals(web, "https://a.example/old")
    assert (moved["status"], moved["redirect"], moved["title"]) == ("301", "https://a.example/a", "")
    assert signals(web, "https://a.example/other") is None, "nobody fetched this page"


@pytest.mark.parametrize("before, after, item, want", [
    (None, SAME, change(), "not fetched"), (SAME, None, change("links"), "not fetched"),
    (SAME, SAME, change("links"), "check by hand"), (SAME, {**SAME, "title": "y"}, change(was="old"), "wrong starting point"),
    (SAME, {**SAME, "title": "y"}, change(), "delivered"), (SAME, SAME, change(), "not delivered"),
    (SAME, {**SAME, "title": "z"}, change(), "not delivered")])
def test_results_are_checked_in_order(load, before, after, item, want):
    assert delivery(load).result(before, after, item) == want


class TestSideEffects:
    def test_a_plan_for_another_page_does_not_count(self, load):
        after = {**SAME, "title": "y", "robots": "noindex"}
        changes = [change(), change("robots", url="/b")]
        assert delivery(load).side_effects(SAME, after, "/a", changes) == [("robots", "x", "noindex")], \
            "robots was planned for /b, not for /a"

    def test_a_redirect_hides_signals_only_if_it_is_live(self, load):
        effects = delivery(load).side_effects
        plan = [change("redirect", "", "https://a.example/b")]
        before = {**SAME, "redirect": "", "status": "404"}
        assert effects(before, {**before, "redirect": "https://a.example/b", "status": "301", "title": ""}, "/a", plan) == []
        assert effects(before, {**before, "status": "200", "title": "New"}, "/a", plan) == [
            ("status", "404", "200"), ("title", "x", "New")]

    def test_unknown_pages_have_no_side_effects(self, load):
        assert delivery(load).side_effects(None, SAME, "/a", []) == delivery(load).side_effects(SAME, None, "/a", []) == []


def test_command(load, capsys):
    m = delivery(load)
    assert m.main([]) == 2
    paths = [str(PRACTICE / name) for name in ("before", "after")]
    assert m.main([*paths, "www.harbourloaf.example", str(PRACTICE / "changes.csv")]) == 0
    out = capsys.readouterr().out
    assert out.count("NOT PLANNED:") == 1 and "wrong starting point" in out


def test_finding_a_delivered_title_is_on_a_page_that_is_now_noindex(load):
    rows = delivery(load).check(FakeWeb(PRACTICE / "before"), FakeWeb(PRACTICE / "after"), "www.harbourloaf.example",
                                load_csv("week12/changes.csv"))
    assert [(r["url"], r["result"]) for r in rows] == [
        ("/bread", "delivered"), ("/visit", "delivered"), ("/orders", "not delivered"), ("/old-menu", "delivered"),
        ("/", "wrong starting point"), ("/cakes", "not fetched")]
    assert [r["side_effects"] for r in rows] == [[("robots", "", "noindex")], [], [], [], [], []], \
        "the title is live, but the page now tells Google to leave it out"

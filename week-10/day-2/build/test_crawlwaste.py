import pytest

from seolab import DATA, load_csv, load_json


def row(path="/", status=200):
    return {"path": path, "status": status}


def site(pages, changes="rarely", found=0, same_day="no"):
    return {"pages": str(pages), "changes": changes, "discovered_not_indexed": str(found), "crawled_same_day": same_day}


@pytest.mark.parametrize("given, want", [
    (row("/a"), "page"), (row("/a", 304), "page"), (row("/a?x=1", 304), "page"), (row("/a?x=1", 301), "redirect"),
    (row("/a?x=1", 404), "error"), (row("/robots.txt", 503), "error"), (row("/robots.txt?x"), "crawl file"),
    (row("/sitemap.xml"), "crawl file"), (row("/a?x=1"), "parameters")])
def test_classes_are_checked_in_order(load, given, want):
    assert load("crawlwaste.py").url_class(given) == want


def test_shares(load):
    assert load("crawlwaste.py").shares([row(), row(), row("/?a=1")]) == {"page": 67, "parameters": 33}


def test_reasons(load):
    act = load("crawlwaste.py").reasons_to_act
    assert act(site(1_000_000, "weekly")) == ["very large, and changes every week"]
    assert act(site(1_000_000, "daily")) == ["very large, and changes every week"], "give only the first size reason"
    assert act(site(10_000, "daily", 2_500)) == ["large, and changes every day", "many URLs are discovered but not indexed"]
    assert act(site(1_000_000, "rarely")) == act(site(9_999, "daily")) == act(site(0)) == []
    assert act(site(2_000_000, "daily", 900_000, "yes")) == [], "its pages are requested on the day they go live"


def test_finding_a_third_of_requests_are_for_sorted_lists_and_the_answer_is_nothing(load):
    bot, m = load("verifybot.py"), load("crawlwaste.py")
    rows = bot.read_log((DATA / "week10" / "access.log").read_text(encoding="utf-8"))
    ranges, dns = load_json("week10/ranges.json"), load_json("week10/dns.json")
    named = m.shares([r for r in rows if "Googlebot" in r["agent"]])
    real = m.shares([r for r in rows if bot.is_verified(r, ranges, dns)])
    assert (named["parameters"], real["parameters"]) == (13, 35), "the false Googlebots hid what the real one does"
    reasons = {s["site"]: m.reasons_to_act(s) for s in load_csv("week10/crawl_sites.csv")}
    assert reasons["quillfern.example"] == [] and reasons["countyarchive.example"] == []
    assert reasons["pocketrecipes.example"] == ["many URLs are discovered but not indexed"], \
        "a small site was flagged. Ask why before you call it a crawling problem"

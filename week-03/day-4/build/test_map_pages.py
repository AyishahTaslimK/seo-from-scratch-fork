import re

from seolab import load_csv, load_json

GROUPS = {"a": "a", "b": "a", "c": "c", "d": "d"}
ROWS = [{"query": "a", "page": "/x", "impressions": "50"}, {"query": "b", "page": "/x", "impressions": "20"},
        {"query": "b", "page": "/y", "impressions": "30"}, {"query": "c", "page": "/z", "impressions": "90"},
        {"query": "c", "page": "/w", "impressions": "10"}, {"query": "unknown", "page": "/q", "impressions": "9"}]


def test_group_pages(load):
    assert load("map_pages.py").group_pages(GROUPS, ROWS) == {"a": {"/x": 70, "/y": 30}, "c": {"/z": 90, "/w": 10}}


def test_competing(load):
    m = load("map_pages.py")
    pages = m.group_pages(GROUPS, ROWS)
    assert m.competing(pages) == {"a": ["/x", "/y"]}, "10% of the impressions is too small a share to count"
    assert m.competing(pages, share=0.1) == {"a": ["/x", "/y"], "c": ["/z", "/w"]}, "exactly the share does count"


def test_gaps(load):
    m = load("map_pages.py")
    assert m.gaps(GROUPS, m.group_pages(GROUPS, ROWS)) == ["d"]


def test_finding_two_of_the_five_gaps_already_have_a_page(load, bench):
    m = load("map_pages.py")
    # groups built here in the same way as day 3's finding, so today does not depend on your day 3
    serps = load_json("serps.json")
    urls = {s: {b["url"] for b in blocks if b["kind"] == "text"} for s, blocks in serps.items()}
    high = {" ".join(re.findall(r"[a-z0-9]+", r["keyword"].lower())): int(r["high"])
            for r in load_csv("keywords/volumes.csv")}
    heads, groups = [], {}
    for k in sorted(high, key=lambda k: (-high[k], k)):
        near = [h for h in heads if len(urls[k] & urls[h]) >= 4]
        groups[k] = max(near, key=lambda h: len(urls[k] & urls[h])) if near else k
        if groups[k] == k:
            heads.append(k)

    pages = m.group_pages(groups, load_csv("keywords/query_pages.csv"))
    q = "https://quillfern.example"
    assert m.competing(pages) == {
        "easy houseplants for beginners": [q + "/plants/easy", q + "/guides/beginner-plants", q + "/blog/best-easy-plants"],
        "low light houseplants": [q + "/guides/low-light-plants", q + "/plants/low-light"]}
    assert m.gaps(groups, pages) == ["how to repot a houseplant", "plant gifts", "plants for cats and low light",
                                     "self watering plant pots", "snake plant care"]
    owned = bench.web.files("quillfern.example")
    for path in ("/guides/repotting", "/pots/self-watering"):
        assert q + path in owned and not bench.page(q + path)["indexed"], \
            f"{path} exists, but it is lost at the crawl stage. It needs a fix, not a new page"

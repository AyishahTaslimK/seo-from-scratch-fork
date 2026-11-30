import pytest

from seolab import read_table
from seolab.bench import Bench, words
from seolab.fakeweb import FakeWeb
from seolab.robots import allowed, deciding_rule

Q = "https://quillfern.example"


@pytest.fixture(scope="module")
def bench():
    return Bench()


@pytest.mark.parametrize("rules,path,want", [
    # Google's own sample situations, read 2026-11-30
    ("allow: /p\ndisallow: /", "/page", True),
    ("allow: /folder\ndisallow: /folder", "/folder/page", True),
    ("allow: /page\ndisallow: /*.htm", "/page.htm", False),
    ("allow: /page\ndisallow: /*.ph", "/page.php5", True),
    ("allow: /$\ndisallow: /", "/", True),
    ("allow: /$\ndisallow: /", "/page.htm", False),
    # the two cases Python's urllib.robotparser gets wrong
    ("disallow: /shop/\nallow: /shop/pots", "/shop/pots", True),
    ("disallow: /*?sort=", "/plants?sort=price", False),
])
def test_robots(rules, path, want):
    assert allowed("user-agent: *\n" + rules, "Googlebot/2.1", path) is want


def test_robots_uses_the_named_group():
    text = "user-agent: *\ndisallow: /\n\nuser-agent: googlebot\ndisallow: /x"
    assert allowed(text, "Googlebot", "/y") and not allowed(text, "OtherBot", "/y")
    assert deciding_rule(text, "Googlebot", "/y") is None


def test_fakeweb():
    web = FakeWeb()
    assert web.fetch(Q + "/").status == 200
    assert web.fetch(Q + "/plants?sort=price").text == web.fetch(Q + "/plants").text
    assert (web.fetch(Q + "/spring-sale").status, web.fetch(Q + "/sale").status) == (302, 301)
    assert web.fetch(Q + "/catalogue").status == 410
    assert web.fetch(Q + "/plants/zz-plant").headers["x-robots-tag"] == "noindex"
    assert web.fetch("https://nowhere.example/").status == 0
    assert web.fetch(Q + "/_server.json").status == 404, "server settings are not public"
    assert web.fetch(Q + "/../podmarsh.example/robots.txt").status == 404, "no path may leave the site"


def test_words():
    assert words("How often to water the Houseplants' glass") == ["often", "water", "houseplant", "glass"]


def test_every_loss_is_planted(bench):
    files = bench.web.files("quillfern.example")
    lost = {u[len(Q):] for u in files if not bench.page(u)["indexed"]}
    assert len(files) == 37
    assert lost == {
        "/guides/winter-care", "/pots/self-watering",                                # never found
        "/guides/repotting", "/guides/reviving-dry-plants", "/basket", "/trade",     # blocked
        "/plants/peace-lily", "/plants/zz-plant", "/plants/fiddle-leaf-fig",         # noindex, canonical
        "/plants/string-of-pearls", "/plants/gift-bundle",                           # thin
    }
    assert all(r["indexed"] for u, r in bench.records.items() if not u.startswith(Q)), \
        "the other sites have no planted faults"


def test_redirects_and_duplicates(bench):
    assert bench.page(Q + "/spring-sale")["hops"] == 3
    assert bench.page(Q + "/winter-sale")["hops"] == -1
    assert bench.page(Q + "/pots?sort=price")["duplicate_of"] == Q + "/pots"
    assert bench.page(Q + "/made-up")["found_by"] == []


def test_ranking(bench):
    assert sum(bench.pagerank.values()) == pytest.approx(1)
    assert bench.position("snake plant", Q + "/plants/snake-plant") == 1
    assert bench.position("aloe vera plant", Q + "/plants/aloe") is None
    query, page = "easy houseplants for beginners", Q + "/blog/best-easy-plants"
    assert bench.position(query, page) is None
    assert [r.position for r in bench.search(query, per_site=None) if r.url == page] == [7], \
        "R6 removes the third Quillfern page"
    assert bench.search("zzzz") == []


def test_rules_add_up(bench):
    for r in bench.search("monstera plant"):
        total = sum(r.rules[k] for k in ("R1", "R2", "R3", "R4")) * r.rules["R5"]
        assert total == pytest.approx(r.score, rel=0.02)


def test_read_table():
    assert read_table("x\n| a | b |\n|---|---|\n| `1` | 2 |\n\ny") == [{"a": "1", "b": "2"}]
    assert read_table("no table") == []

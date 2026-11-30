from collections import Counter

import pytest

from seolab.fakeweb import Response

Q = "https://quillfern.example"


class Web:
    def __init__(self, pages):
        self.pages = pages

    def fetch(self, url):
        status, rest = self.pages[url.replace("https://t.example", "")]
        return Response(url, status, {"location": rest}) if 300 <= status < 400 else Response(url, status, {}, rest)


def statuses(load):
    load("fetchlog.py")
    return load("statuses.py")


def test_looks_missing(load):
    m = statuses(load)
    assert m.looks_missing("<title>PAGE NOT FOUND</title>")
    assert m.looks_missing("<h1>Sorry, we can’t find that page</h1>"), "that is a curly apostrophe"
    assert not m.looks_missing("<h1>How to find a lost plant label</h1>")


@pytest.mark.parametrize("pages,want", [
    ({"/a": (200, "hello")}, "ok"),
    ({"/a": (301, "/b"), "/b": (200, "hello")}, "redirect"),
    ({"/a": (301, "/b"), "/b": (302, "/c"), "/c": (200, "hello")}, "chain"),
    ({"/a": (301, "/b"), "/b": (301, "/a")}, "loop"),
    ({"/a": (301, "/"), "/": (200, "home")}, "redirect to home"),
    ({"/a": (200, "It is no longer available.")}, "soft 404"),
    ({"/a": (301, "/b"), "/b": (404, "")}, "gone"),
    ({"/a": (410, "")}, "gone"),
    ({"/a": (429, "")}, "server error"),
    ({"/a": (503, "")}, "server error"),
    ({"/a": (403, "")}, "other error"),
])
def test_classify(load, pages, want):
    assert statuses(load).classify(Web(pages), "https://t.example/a") == want


def test_the_home_page_itself_is_ok(load):
    assert statuses(load).classify(Web({"/": (200, "home")}), "https://t.example/") == "ok"


def test_finding_the_bench_indexes_a_soft_404(load, bench2):
    m = statuses(load)
    urls = [u for u, r in bench2.records.items() if u.startswith(Q) and not r["blocked"]]
    labels = {u.replace(Q, ""): m.classify(bench2.web, u) for u in urls}
    assert Counter(labels.values()) == {"ok": 57, "gone": 2, "server error": 2, "soft 404": 2, "chain": 2,
                                        "loop": 2, "redirect": 1, "redirect to home": 1}
    assert labels["/plants/venus"] == "redirect to home"
    assert labels["/plants/orchid"] == "soft 404" and bench2.page(Q + "/plants/orchid")["indexed"], \
        "it says 200 and has plenty of words, so the bench keeps a page that only says sorry"

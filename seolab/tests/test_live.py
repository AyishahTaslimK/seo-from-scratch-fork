"""seolab.live, with a mock transport. Nothing here uses the network."""

import json
from datetime import date

import httpx
import pytest

from seolab import live
from seolab.bench import Bench
from seolab.fakeweb import FakeWeb

SCOPE = {"site": "https://www.a.example", "permission": {"given_by": "the owner", "date": "2026-11-01", "covers": "three pages"},
         "urls": ["/one", "/old", "/gone", "/secret", "/file", "https://www.a.example/one"]}
HTML = {"content-type": "text/html; charset=utf-8"}
PAGES = {
    "/robots.txt": (200, {}, "User-agent: *\nDisallow: /secret\nSitemap: https://www.a.example/sitemap.xml\n"),
    "/sitemap.xml": (200, {}, '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://www.a.example/one'
                              "</loc></url><url><loc>https://www.a.example/not-ours</loc></url></urlset>"),
    "/": (200, HTML, '<title>Home</title><a href="/one">1</a><a href="/elsewhere">2</a>'),
    "/one": (200, {**HTML, "x-robots-tag": "noindex"}, "<title>Café</title>"),
    "/old": (301, {"location": "/elsewhere"}, ""),
    "/gone": (410, HTML, "gone"),
    "/file": (200, {"content-type": "application/pdf"}, "%PDF"),
}


def copy(tmp_path, pages=PAGES, scope=SCOPE, out="private/before"):
    asked, waits = [], []

    def answer(request):
        asked.append(request)
        status, headers, text = pages.get(request.url.path, (404, HTML, "missing"))
        return httpx.Response(status, headers=headers, content=text.encode() if isinstance(text, str) else text)

    with httpx.Client(transport=httpx.MockTransport(answer)) as client:
        try:
            lines = live.copy_site(scope, tmp_path / out, client, waits.append, tmp_path)
        except live.Stop as stop:
            return str(stop), asked, waits
    return lines, asked, waits


def test_a_copy_works_offline(tmp_path):
    lines, asked, waits = copy(tmp_path)
    assert [r.url.path for r in asked] == ["/robots.txt", "/", "/one", "/old", "/gone", "/file", "/sitemap.xml"], \
        "nothing that is blocked, linked or a redirect's target"
    assert all(live.NAME in r.headers["user-agent"] and "cookie" not in r.headers for r in asked)
    assert waits == [live.DELAY] * len(asked)
    assert "not fetched: robots.txt blocks /secret" in lines and "1 of your pages are in the sitemap" in lines
    bench, site = Bench(FakeWeb(tmp_path / "private/before")), "https://www.a.example"
    one = bench.page(f"{site}/one")
    assert (one["status"], one["noindex"], one["found_by"]) == (200, "header", ["sitemap", "copy", "link"])
    assert "Café" in bench.web.fetch(f"{site}/one").text
    assert bench.page(f"{site}/gone")["status"] == 410 and bench.page(f"{site}/secret")["blocked"]
    assert bench.page(f"{site}/old")["location"] == f"{site}/elsewhere"
    assert bench.page(f"{site}/elsewhere")["status"] == 0, "a page that nobody fetched is not a broken page"
    assert bench.web.fetch(f"{site}/file").status == 0, "the PDF was not saved"


@pytest.mark.parametrize("change, message", [
    ({"permission": {}}, "permission"), ({"permission": None}, "permission"),
    ({"permission": {"given_by": "REPLACE ME", "date": "2026-11-01", "covers": "x"}}, "given_by"),
    ({"permission": {**SCOPE["permission"], "date": "soon"}}, "YYYY-MM-DD"),
    ({"permission": {**SCOPE["permission"], "date": "2999-01-01"}}, "future"),
    ({"site": "http://www.a.example"}, "https"), ({"site": "https://me:pw@www.a.example"}, "sign-in"),
    ({"site": "https://localhost"}, "must look like"), ({"site": "https://www.a.example:8443"}, "port"),
    ({"urls": []}, "list"), ({"urls": "/one"}, "list"), ({"urls": ["https://b.example/"]}, "not on"),
    ({"urls": ["//b.example/x"]}, "not on"), ({"urls": ["/one?id=1"]}, "query"),
    ({"urls": ["/robots.txt"]}, "cannot be copied"), ({"urls": ["/_server.json"]}, "cannot be copied"),
    ({"urls": [f"/{n}" for n in range(30)]}, "30 URLs or fewer")])
def test_scope_is_checked_before_any_request(tmp_path, change, message):
    stopped, asked, _ = copy(tmp_path, scope={**SCOPE, **change})
    assert isinstance(stopped, str) and message in stopped and not asked


def test_dates_and_the_whole_scope(tmp_path):
    assert live.read_scope(SCOPE, date(2026, 11, 1)) == ("www.a.example", ["/", "/one", "/old", "/gone", "/secret", "/file"])
    with pytest.raises(live.Stop):
        live.read_scope(["not", "an", "object"])


def test_it_only_writes_to_a_new_private_folder(tmp_path):
    for out in ("public", "private", "private/../public"):
        stopped, asked, _ = copy(tmp_path, out=out)
        assert "inside private/" in stopped and not asked
    copy(tmp_path)
    stopped, asked, _ = copy(tmp_path)
    assert "already exists" in stopped and not asked


@pytest.mark.parametrize("status, message", [(503, "503"), (429, "429"), (301, "redirects")])
def test_it_stops_when_robots_cannot_be_read(tmp_path, status, message):
    stopped, asked, _ = copy(tmp_path, {**PAGES, "/robots.txt": (status, {"location": "/x"}, "")})
    assert message in stopped and len(asked) == 1 and not (tmp_path / "private").exists()


def test_missing_robots_allows_everything_and_trouble_stops_the_copy(tmp_path):
    pages = {**PAGES, "/robots.txt": (404, {}, ""), "/one": (503, {}, "")}
    stopped, asked, _ = copy(tmp_path, pages)
    assert "Stop for today" in stopped and [r.url.path for r in asked] == ["/robots.txt", "/", "/one"]
    web = FakeWeb(tmp_path / "private/before")
    assert web.fetch("https://www.a.example/").status == 200
    assert web.fetch("https://www.a.example/old").status == 0, "a copy that stopped early must not look like 404s"


def test_network_errors_stop(tmp_path):
    def fail(request):
        raise httpx.ConnectError("no")

    with httpx.Client(transport=httpx.MockTransport(fail)) as client, pytest.raises(live.Stop, match="ConnectError"):
        live.copy_site(SCOPE, tmp_path / "private/x", client, lambda _: None, tmp_path)


def test_big_pages_odd_text_and_clashing_names(tmp_path):
    pages = {"/": (200, HTML, "x" * (live.MAX_BYTES + 500)), "/a": (200, HTML, "one"), "/a/": (200, HTML, "two"),
             "/b.c": (200, HTML, "three"), "/b.c/d": (200, HTML, "four"),
             "/odd": (200, {"content-type": "text/html; charset=no-such-code"}, b"caf\xc3\xa9")}
    lines, _, _ = copy(tmp_path, pages, {**SCOPE, "urls": ["/a", "/a/", "/b.c", "/b.c/d", "/odd"]})
    site = tmp_path / "private/before/www.a.example"
    assert len((site / "index.html").read_text()) == live.MAX_BYTES
    assert (site / "a.html").read_text() == "one" and (site / "odd.html").read_text(encoding="utf-8") == "café"
    assert sum(line.startswith("not saved") for line in lines) == 2
    assert "/b.c/d" not in json.loads((site / "_server.json").read_text())["fetched"]


def test_a_path_cannot_leave_the_site_folder(tmp_path):
    for url in ("/../../escape", "/a/..\\b", "/a//b", "/%2e%2e/x/../../../y"):
        try:
            _, paths = live.read_scope({**SCOPE, "urls": [url]}, date(2026, 11, 30))
        except live.Stop:
            continue
        for path in paths:
            file = live.target_file(tmp_path / "site", path)
            assert file is None or file.is_relative_to((tmp_path / "site").resolve())


def test_command_reports_a_stop(tmp_path, capsys):
    scope = tmp_path / "scope.json"
    scope.write_text("{}")
    assert live.main([str(scope), "private/x"]) == 1 and "permission" in capsys.readouterr().out
    assert live.main([str(tmp_path / "none.json"), "private/x"]) == 1
    assert live.main([]) == 2

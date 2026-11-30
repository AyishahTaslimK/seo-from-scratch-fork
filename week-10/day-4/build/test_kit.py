import csv
import json

from seolab import load_csv
from seolab.bench import Bench
from seolab.fakeweb import FakeWeb

PARTS = ("fetchlog.py", "statuses.py", "directives.py", "canonicals.py", "onpage.py", "richdata.py")
A = "https://a.example"
TEXT = "<p>Here are more than twelve words of text, so that the bench can keep this page about {}.</p>"


def kit(load):
    for name in PARTS:
        load(name)
    return load("kit.py")


def page(title, *links, head="", text=None):
    body = "".join(f'<a href="{link}">{link}</a>' for link in links)
    return f"<title>{title}</title>{head}<main><h1>{title}</h1>{text or TEXT.format(title)}{body}</main>"


def build(tmp_path, files, robots="", listed=(), **server):
    root = tmp_path / "a.example"
    for name, html in {"index.html": page("Home"), **files}.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(html)
    (root / "robots.txt").write_text(f"User-agent: *\n{robots}\nSitemap: {A}/sitemap.xml\n")
    (root / "sitemap.xml").write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{A}{p}</loc></url>" for p in listed) + "</urlset>")
    (root / "_server.json").write_text(json.dumps(server))
    return Bench(FakeWeb(tmp_path))


def test_one_redirect_can_have_two_faults(load, tmp_path):
    web = build(tmp_path, {"new-pots.html": page("New pots")}, status={"/lost": 503}, redirects={
        "/pots": [301, "/new-pots"], "/a": [301, "/pots"], "/old": [301, "/new-pots"], "/new": [301, "/"],
        "/gone": [301, "/lost"], "/x": [302, "/z"], "/z": [302, "/y"], "/y": [302, "/z"]}).web
    faults = kit(load).url_faults
    assert faults(web, f"{A}/pots") == faults(web, f"{A}/new-pots") == []
    assert faults(web, f"{A}/a") == [("redirect chain", f"{A}/pots"), ("wrong redirect", f"{A}/new-pots")]
    assert faults(web, f"{A}/old") == [("wrong redirect", f"{A}/new-pots")]
    assert faults(web, f"{A}/new") == [("wrong redirect", f"{A}/")], "always ask about a redirect to the home page"
    assert faults(web, f"{A}/gone") == [("broken page", f"{A}/lost")]
    assert faults(web, f"{A}/x") == [("redirect loop", f"{A}/y")], "/x only leads to the loop"


def test_too_many_redirects_use_every_hop(load, tmp_path):
    web = build(tmp_path, {}, redirects={f"/r{n:02}": [301, f"/r{n + 1:02}"] for n in range(15)}).web
    assert kit(load).url_faults(web, f"{A}/r00") == [("redirect loop", f"{A}/r00")]


def test_links_to_one_bad_page_are_symptoms(load, tmp_path):
    files = {"index.html": page("Home", "/b", "/c", "/lost", "/lost"), "b.html": page("Bee", "/lost", "/lost-too"),
             "c.html": page("Sea", "/lost"), "lost-too.html": page("Lost", text="<p>Page not found</p>")}
    found = kit(load).symptoms(build(tmp_path, files, listed=["/lost"]), "a.example")
    assert found == [("broken page", f"{A}/lost", url) for url in (f"{A}/", f"{A}/b", f"{A}/c", f"{A}/lost")] + [
        ("broken page", f"{A}/lost-too", f"{A}/b")]


def test_page_checks(load, tmp_path):
    bad = '<script type="application/ld+json">{</script>'
    files = {"index.html": page("Home", "/p/one", "/p/two", "/p/copy", "/hidden", "/secret", "/draft", "/old-alone"),
             "p/one.html": page("Same", head=bad), "p/two.html": page("SAME", "/p/two"),
             "p/copy.html": page("Same", head='<link rel="canonical" href="/p/lost">'),
             "hidden.html": page("Hidden", head='<meta name="robots" content="none">'),
             "draft.html": page("Draft", head='<meta name="robots" content="noindex">'),
             "lonely.html": page("Lonely", "/lonely"), "alone.html": page("Alone")}
    bench = build(tmp_path, files, robots="Disallow: /secret", redirects={"/old-alone": [301, "/alone"]},
                  listed=["/", "/hidden", "/secret", "/lonely", "/alone"])
    assert kit(load).symptoms(bench, "a.example") == [
        ("blocked", "disallow: /secret", f"{A}/secret"),
        ("canonical", f"{A}/p/lost", f"{A}/p/copy"),
        ("duplicate title", "same", f"{A}/p/one"), ("duplicate title", "same", f"{A}/p/two"),
        ("no links", f"{A}/lonely", f"{A}/lonely"),
        ("noindex", f"{A}/hidden", f"{A}/hidden"),
        ("structured data", "/p", f"{A}/p/one"),
    ], "/draft is not listed, and a redirect leads to /alone. A page's link to itself does not count"


def test_pages_that_nobody_fetched_are_not_faults(load, tmp_path):
    files = {"index.html": page("Home", "/later", "/moved", head='<link rel="canonical" href="/later-too">')}
    bench = build(tmp_path, files, listed=["/later"], fetched=["/", "/moved"], redirects={"/moved": [301, "/later"]})
    assert bench.page(f"{A}/later")["status"] == 0
    assert kit(load).symptoms(bench, "a.example") == [], "we know nothing about a page with status 0, even as a target"


class TestCauses:
    def test_symptoms_are_grouped(self, load):
        found = [("noindex", "x", "x"), ("broken page", "y", "b"), ("broken page", "y", "a"), ("broken page", "y", "a")]
        assert kit(load).causes(found) == [{"cause": "broken page", "change": "y", "urls": ["a", "b"]},
                                           {"cause": "noindex", "change": "x", "urls": ["x"]}]

    def test_a_lost_parent_explains_pages_without_links(self, load):
        alone = [("no links", f"{A}/{p}", f"{A}/{p}") for p in ("pots/red", "pots/blue", "bags/big", "hats/top")]
        lost = [("blocked", "disallow: /bags$", f"{A}/bags"), ("broken page", f"{A}/pots", f"{A}/")]
        assert kit(load).causes(alone + lost) == [
            {"cause": "blocked", "change": "disallow: /bags$", "urls": [f"{A}/bags", f"{A}/bags/big"]},
            {"cause": "broken page", "change": f"{A}/pots", "urls": [f"{A}/", f"{A}/pots/blue", f"{A}/pots/red"]},
            {"cause": "no links", "change": f"{A}/hats/top", "urls": [f"{A}/hats/top"]}]


def test_rank(load):
    rows = [{"cause": "a", "change": "2", "urls": ["x"]}, {"cause": "a", "change": "1", "urls": ["x"]},
            {"cause": "a", "change": "3", "urls": ["x", "y"]}, {"cause": "b", "change": "1", "urls": ["x"]}]
    ranked = kit(load).rank(rows, {"a": (1, 3, 2), "b": (2, 1, 1)})
    assert [(r["cause"], r["change"], r["score"]) for r in ranked] == [
        ("b", "1", 2), ("a", "3", 1.5), ("a", "1", 1.5), ("a", "2", 1.5)]
    assert "score" not in rows[0], "copy each row"


def test_command_works_on_another_folder(load, tmp_path, capsys):
    build(tmp_path / "web", {"index.html": page("Home", "/lost")})
    out = tmp_path / "out.csv"
    assert kit(load).main(["a.example", "--folder", str(tmp_path / "web"), "--save", str(out)]) == 0
    assert "1 symptoms, 1 candidate causes" in capsys.readouterr().out
    with out.open(newline="") as f:
        assert list(csv.DictReader(f)) == [{"cause": "broken page", "change": f"{A}/lost", "urls": f"{A}/",
                                            "evidence": "seen on 1 URLs", "owner": "", "fix": "", "check": ""}]


def test_finding_42_symptoms_have_25_causes(load, bench2):
    m = kit(load)
    found = m.symptoms(bench2, "quillfern.example")
    want = [(r["symptom"], r["change"], r["url"]) for r in load_csv("week10/symptoms.csv")]
    assert found == sorted(want)
    causes = m.causes(found)
    assert (len(found), len(causes)) == (42, 25)
    first = m.rank(causes)[0]["cause"]
    changed = m.rank(causes, {**m.SCORES, "blocked": (3, 3, 2)})[0]["cause"]
    assert (first, changed) == ("blocked", "canonical"), "one effort score changed, and so did the first job"

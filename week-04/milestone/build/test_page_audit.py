from collections import Counter

from seolab import load_csv, load_json
from seolab.check_page import FACTS

Q = "https://quillfern.example"


def auditor(load):
    for name in ("onpage.py", "coverage.py", "claims.py", "inventory.py"):
        load(name)
    return load("page_audit.py")


def rows(load, bench2):
    pages = {u: bench2.web.fetch(u).text for u in bench2.docs if u.startswith(Q + "/")}
    return auditor(load).audit(pages, load_json("week4/briefs.json"), load_csv(str(FACTS / "business.csv")))


def test_counts(load, bench2):
    assert Counter(r["check"] for r in rows(load, bench2)) == {
        "on-page": 26, "unanswered": 16, "similar": 16, "check claim": 2, "alt text": 1}


def test_one_page_in_order(load, bench2):
    got = [(r["check"], r["detail"]) for r in rows(load, bench2) if r["url"] == Q + "/plants/aloe"]
    assert got[:3] == [("on-page", "duplicate title"), ("on-page", "title and h1 share no words"),
                       ("on-page", "no description")]
    assert [c for c, _ in got[3:]] == ["unanswered"] * 4 + ["check claim"] and got[-1][1] == "41"


def test_similar_pages_come_last(load, bench2):
    got = rows(load, bench2)
    first = [r["check"] for r in got].index("similar")
    assert got[first] == {"url": Q + "/blog/best-easy-plants", "check": "similar",
                          "detail": Q + "/journal/easy-care (0.87)"}
    assert all(r["check"] == "similar" for r in got[first:])


def test_report_format(load):
    got = auditor(load).report([{"url": "u", "check": "on-page", "detail": "no description"},
                                {"url": "u", "check": "alt text", "detail": "1 missing"}])
    assert got == ("# Page audit\n\n2 things to look at on 1 pages.\n\n| Page | Check | Detail |\n|---|---|---|\n"
                   "| u | on-page | no description |\n| u | alt text | 1 missing |\n")


def test_command_reads_your_edited_pages(load, tmp_path, capsys):
    page = tmp_path / "quillfern.example/guides/humidity.html"
    page.parent.mkdir(parents=True)
    page.write_text("<title>Humidity</title><meta name='description' content='Dry rooms.'><main><h1>Humidity</h1>"
                    "<p>Heated rooms have dry air, so keep your plants away from the radiators.</p><img></main>")
    assert auditor(load).main([str(tmp_path)]) == 0
    assert f"| {Q}/guides/humidity | alt text | 1 missing |" in capsys.readouterr().out

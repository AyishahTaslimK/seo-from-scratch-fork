from collections import Counter

Q = "https://quillfern.example"


def reporter(load):
    for name in ("fetchlog.py", "directives.py", "statuses.py", "canonicals.py", "sitemaps.py"):
        load(name)
    return load("index_report.py")


def test_every_url_has_one_state(load, bench2):
    rows = reporter(load).build(bench2, "quillfern.example")
    assert len(rows) == len({r["url"] for r in rows}) == 77
    assert Counter(r["state"] for r in rows) == {
        "not found": 2, "blocked": 6, "failing": 8, "redirect": 4, "noindex": 4, "canonical": 11, "thin": 1,
        "check": 2, "ready": 39}


def test_reasons(load, bench2):
    got = {r["url"].replace(Q, ""): (r["state"], r["reason"])
           for r in reporter(load).build(bench2, "quillfern.example")}
    assert got["/trade"] == ("blocked", "disallow: /trade, and its noindex cannot be read")
    assert got["/guides/repotting"] == ("blocked", "disallow: /guides/re")
    assert got["/plants/orchid"] == ("failing", "soft 404"), "the bench indexes this page. Your report should not"
    assert got["/plants/venus"] == ("redirect", "redirect to home")
    assert got["/guides/care-sheet"] == ("noindex", "crawlers can read it")
    assert got["/plants/monstera-large"] == ("canonical", "target is noindex")
    assert got["/plants?sort=price"] == ("canonical", "names the page it copies")
    assert got["/pots?sort=price"] == ("canonical", "same text as " + Q + "/pots")
    assert got["/plants/aloe"] == ("check", "no canonical")


def test_order(load, bench2):
    m = reporter(load)
    rows = m.build(bench2, "quillfern.example")
    assert rows == sorted(rows, key=lambda r: (m.ORDER.index(r["state"]), r["url"]))


def test_report(load):
    m = reporter(load)
    text = m.report([{"url": "u", "state": "thin", "reason": "too little text"},
                     {"url": "v", "state": "ready", "reason": "can be indexed"}],
                    [("v", None)], {"remove": [], "add": ["w"]})
    assert text == ("# Indexing report\n\n2 URLs: 0 not found, 0 blocked, 0 failing, 0 redirect, 0 noindex, "
                    "0 canonical, 1 thin, 0 check, 1 ready.\n\nSitemap: 1 entries, 0 that should not be there, "
                    "1 missing. Dates: none.\n\n| URL | State | Reason |\n|---|---|---|\n"
                    "| u | thin | too little text |\n")


def test_command_reads_your_edited_files(load, tmp_path, capsys):
    site = tmp_path / "quillfern.example"
    site.mkdir()
    (site / "robots.txt").write_text("User-agent: *\nDisallow: /basket\n\nSitemap: " + Q + "/sitemap.xml\n")
    assert reporter(load).main([str(tmp_path)]) == 0
    text = capsys.readouterr().out
    assert "| " + Q + "/trade | noindex | crawlers can read it |" in text
    assert "/guides/repotting | blocked" not in text

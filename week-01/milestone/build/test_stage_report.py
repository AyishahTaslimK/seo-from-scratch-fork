from seolab import load_csv

WANT = [
    ("/pots/self-watering", "crawl", "not found"),
    ("/guides/reviving-dry-plants", "crawl", "blocked by robots.txt"),
    ("/plants/calathea", "crawl", "status 503"),
    ("/winter-sale", "crawl", "redirect loop"),
    ("/trade", "crawl", "blocked by robots.txt"),
    ("/plants/peace-lily", "index", "noindex (meta)"),
    ("/plants/gift-bundle", "index", "too little text"),
    ("/pots?sort=price", "index", "duplicate"),
    ("/blog/best-easy-plants", "rank", "not in the top 10"),
    ("/shops/leeds", "click", "shown but rarely clicked"),
    ("/plants/snake-plant", "none", "working"),
    ("/guides/humidity", "none", "working"),
]


def reporter(load):
    load("explain.py")
    return load("stage_report.py")


def test_twelve_pages(load, bench):
    rows = reporter(load).diagnose_rows(bench, load_csv("week1/milestone_pages.csv"))
    assert [(r["url"].replace("https://quillfern.example", ""), r["stage"], r["reason"]) for r in rows] == WANT


def test_sorted_by_stage(load, bench):
    rows = list(reversed(load_csv("week1/milestone_pages.csv")))
    stages = [r["stage"] for r in reporter(load).diagnose_rows(bench, rows)]
    assert stages == ["crawl"] * 5 + ["index"] * 3 + ["rank", "click", "none", "none"]


def test_report_format(load):
    rows = [{"url": "u", "query": "q", "stage": "rank", "reason": "not in the top 10"}]
    assert reporter(load).report(rows) == (
        "# Stage report\n\n1 pages: 0 crawl, 0 index, 1 rank, 0 click, 0 none.\n\n"
        "| Page | Search | Stage | Reason |\n|---|---|---|---|\n| u | q | rank | not in the top 10 |\n")


def test_command(load, tmp_path, capsys):
    path = tmp_path / "unseen.csv"
    path.write_text("url,query,impressions,clicks\nhttps://quillfern.example/catalogue,plant catalogue,0,0\n")
    assert reporter(load).main([str(path)]) == 0
    assert "| crawl | status 410 |" in capsys.readouterr().out

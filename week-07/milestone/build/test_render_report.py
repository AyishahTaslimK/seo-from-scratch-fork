def reporter(load):
    for name in ("renderdiff.py", "parity.py", "vitals.py", "waterfall.py"):
        load(name)
    return load("render_report.py")


def test_pages(load):
    rows = [(r["page"], r["check"], r["detail"]) for r in reporter(load).page_rows()]
    assert rows == [
        ("/plant-finder", "script", "most text needs a script"),
        ("/plant-finder", "script", "some choices are not links"),
        ("/plants", "script", "most text needs a script"), ("/plants", "script", "links need a script"),
        ("/plants", "phone", "4 links missing"),
        ("/plants/monstera", "script", "a script changes the canonical"),
        ("/plants/monstera", "phone", "1 types missing"),
        ("/plants/zz-plant", "script", "a script removes noindex"),
        ("/shops/leeds", "phone", "1 headings missing"), ("/shops/leeds", "phone", "2 paragraphs missing"),
        ("/shops/leeds", "phone", "1 links missing")]


def test_speeds(load):
    rows = {(r["template"], r["device"]): (r["loads"], r["verdict"], r["problem"], r["lab"])
            for r in reporter(load).speed_rows()}
    assert list(rows) == sorted(rows) and len(rows) == 9
    assert rows[("product", "mobile")] == (200, "fail", "lcp_ms 3904", "load delay")
    assert rows[("category", "mobile")] == (180, "fail", "inp_ms 340", "-"), "the lab runs cannot explain a slow tap"
    assert rows[("guide", "desktop")] == (100, "fail", "cls 0.164", "-")
    assert rows[("gift", "mobile")] == (14, "too few", "-", "-"), "its lab run is slow, but 14 visits prove little"
    assert rows[("home", "mobile")] == (160, "pass", "-", "-")


def test_report_format(load):
    text = reporter(load).report(
        [{"page": "/a", "check": "phone", "detail": "4 links missing"}],
        [{"template": "t", "device": "mobile", "loads": 80, "verdict": "pass", "problem": "-", "lab": "-"}])
    assert text == (
        "# Rendering and speed\n\n## Pages\n\n| Page | Check | Detail |\n|---|---|---|\n"
        "| /a | phone | 4 links missing |\n\n## Speed (75th percentile, from real visits)\n\n"
        "| Template | Device | Loads | Verdict | Problem | Look first at |\n|---|---|---|---|---|---|\n"
        "| t | mobile | 80 | pass | - | - |\n")


def test_command(load, capsys):
    m = reporter(load)
    assert m.main([]) == 0
    assert capsys.readouterr().out == m.report(m.page_rows(), m.speed_rows())

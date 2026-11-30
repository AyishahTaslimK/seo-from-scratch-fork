def reporter(load):
    for name in ("backlinks.py", "linkrisk.py", "linkgap.py", "reclaim.py"):
        load(name)
    return load("link_report.py")


def test_numbers(load):
    data = reporter(load).collect()
    assert (data["links"], data["sites"], data["largest"], data["largest_links"]) == (
        212, 19, "plantpartners.example", 180)
    assert len(data["flagged"]) == 10 and len(data["prospects"]) == 6 and len(data["broken"]) == 5


def test_the_report_shows_its_mistakes(load):
    m = reporter(load)
    lines = m.report(m.collect()).splitlines()
    assert "212 links from 19 sites. plantpartners.example has 180 of them (85%)." in lines
    assert "10 sites flagged: 5 problems and 5 false alarms. The flags missed 1." in lines
    assert "| schoolblogs-1.example | same day and words | no problem |" in lines
    assert "| homestylejournal.example | not flagged | a problem |" in lines
    assert "| /guides/watering-chart | 3 | ask a person |" in lines


def test_report_format(load):
    data = {"links": 8, "sites": 2, "largest": "a.example", "largest_links": 5,
            "flagged": {"b.example": ["many links", "sales words"]},
            "review": {"right": [], "false_alarm": [], "missed": ["c.example"]},
            "prospects": [{"site": "p.example", "topic": "plants", "rivals": 2}],
            "broken": [{"path": "/x", "sites": 3, "action": "ask a person"}]}
    assert reporter(load).report(data) == (
        "# Link report\n\n8 links from 2 sites. a.example has 5 of them (62%).\n\n## For a person to check\n\n"
        "1 sites flagged: 0 problems and 0 false alarms. The flags missed 1.\n\n"
        "| Site | Reasons | A person found |\n|---|---|---|\n| b.example | many links, sales words | not checked |\n"
        "| c.example | not flagged | a problem |\n\n## Prospects, by fit\n\n| Site | Topic | Rivals |\n|---|---|---|\n"
        "| p.example | plants | 2 |\n\n## Broken targets\n\n| Page | Sites | Action |\n|---|---|---|\n"
        "| /x | 3 | ask a person |\n")


def test_command(load, capsys):
    m = reporter(load)
    assert m.main([]) == 0
    assert capsys.readouterr().out == m.report(m.collect())

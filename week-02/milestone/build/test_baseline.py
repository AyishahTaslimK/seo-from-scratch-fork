def report(load):
    for name in ("gsc.py", "reconcile.py", "segment.py", "compare.py"):
        load(name)
    return load("baseline.py")


def test_dates_and_clicks(load):
    text = report(load).build()
    assert text.startswith("# Search baseline\n\n2026-10-26 to 2026-11-22, against 2026-09-28 to 2026-10-25.\n")
    assert "5877 clicks, +36.5% on the previous 28 days.\n" in text
    assert "Listed searches account for 4809; 1068 (18.2%) have no search listed.\n" in text


def test_both_positions(load):
    text = report(load).build()
    assert "All listed searches: 7.90 to 14.82.\n" in text
    assert "Searches in both periods: 7.90 to 6.25.\n" in text, \
        "report both, or the reader takes the wrong one away"


def test_segments_start_with_the_fall(load):
    rows = [line for line in report(load).build().splitlines() if line.startswith("| ")][1:]
    assert rows == ["| non-brand mobile | 1509 | 1224 | -18.9% |", "| brand desktop | 409 | 797 | +94.9% |",
                    "| non-brand desktop | 774 | 1327 | +71.4% |", "| brand mobile | 823 | 1461 | +77.5% |"]


def test_pages(load):
    assert report(load).build().endswith(
        "Clicks rose on 19 of 22 pages.\n"
        "Last year, page clicks rose 13.8% between the same weeks. Allowing for that, 13 pages rose.\n")


def test_command(load, tmp_path, capsys):
    m = report(load)
    assert m.main([]) == 0
    printed = capsys.readouterr().out
    out = tmp_path / "report.md"
    assert m.main(["--out", str(out)]) == 0
    assert out.read_text() == printed == m.build()

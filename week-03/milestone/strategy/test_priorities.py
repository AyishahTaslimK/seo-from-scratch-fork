import csv
from io import StringIO

from seolab import read_table

SECTIONS = {"How I chose": 80, "The first ten": 0, "What would change the order": 60}


def chosen(source):
    rows = [r for r in csv.DictReader(StringIO(source("KEYWORD_MAP.csv"))) if r.get("priority")]
    rows.sort(key=lambda r: int(r["priority"]))
    assert [r["priority"] for r in rows] == [str(n) for n in range(1, 11)], "number ten groups from 1 to 10"
    return rows


def test_whole_map_is_there(source):
    assert len(list(csv.DictReader(StringIO(source("KEYWORD_MAP.csv"))))) >= 18, "copy all of your day 4 rows"


def test_first_ten(source):
    rows = chosen(source)
    assert all(r["action"] != "skip" for r in rows)
    assert any(r["action"] == "fix" for r in rows[:3]), \
        "a finished page that search engines cannot read is often the cheapest place to start"
    assert len({r["page"] for r in rows}) == 10, "choose ten different pages"


def test_table_matches_the_map(source, written):
    table = read_table(written("PRIORITIES.md", SECTIONS)["The first ten"])
    assert [(r["Priority"], r["Page"]) for r in table] == [(r["priority"], r["page"]) for r in chosen(source)]
    for row in table:
        assert len(row["Why now"].split()) >= 5 and len(row["How we will check"].split()) >= 5, row["Page"]


def test_no_promises(written):
    text = " ".join(written("PRIORITIES.md", SECTIONS).values()).lower()
    assert "will rank" not in text and "guarantee" not in text, "nobody can promise a ranking"

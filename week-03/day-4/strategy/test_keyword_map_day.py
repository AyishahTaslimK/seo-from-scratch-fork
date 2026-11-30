import csv
from io import StringIO

SECTIONS = {"The gaps": 80, "The competing pages": 80, "What the map leaves out": 40}
ACTIONS = {"keep", "fix", "merge", "new", "skip"}
INTENTS = {"learn", "buy", "visit", "go", "mixed"}


def rows(source, name):
    return list(csv.DictReader(StringIO(source(name))))


def keyword_map(source):
    table = rows(source, "KEYWORD_MAP.csv")
    assert table, "the map is empty"
    return {r["group"]: r for r in table}


def test_one_row_for_each_group(source):
    keyword_map(source)  # fails here if the map is empty
    table = [r["group"] for r in rows(source, "KEYWORD_MAP.csv")]
    groups = {r.get("group") for r in rows(source, "clusters.csv")}
    assert sorted(table) == sorted(groups, key=str), "the map and clusters.csv need the same groups, each once"


def test_values(source):
    for group, row in keyword_map(source).items():
        assert row["action"] in ACTIONS and row["intent"] in INTENTS, f"check the action and intent for {group!r}"
        assert (row["page"] == "") == (row["action"] == "skip"), f"{group!r}: only 'skip' leaves the page empty"
        assert row["page"] == "" or row["page"].startswith("/"), f"{group!r}: write a path, such as /plants"
        assert len(row["note"].split()) >= 5, f"{group!r}: say why"


def test_one_main_group_for_each_page(source):
    table, used = keyword_map(source), {}
    for group, row in table.items():
        if row["page"]:
            used.setdefault(row["page"], []).append(group)
    for page, groups in used.items():
        if len(groups) > 1:
            assert all("share" in table[g]["note"].lower() for g in groups), \
                f"{page} is used for {groups}. Either choose one, or say in both notes why they can share it"


def test_finding_two_gaps_are_lost_pages(source):
    table = keyword_map(source)
    for group, page in (("how to repot a houseplant", "/guides/repotting"),
                        ("self watering plant pots", "/pots/self-watering")):
        assert (table[group]["page"], table[group]["action"]) == (page, "fix"), \
            f"a page for {group!r} already exists. Find out which stage loses it before you write another"


def test_beginner_pages_are_merged(source):
    assert keyword_map(source)["easy houseplants for beginners"]["action"] == "merge", \
        "three pages share these searches"


def test_new_pages_are_new(source, bench):
    owned = bench.web.files("quillfern.example")
    for group, row in keyword_map(source).items():
        exists = "https://quillfern.example" + row["page"] in owned
        if row["action"] == "new":
            assert not exists, f"{group!r}: {row['page']} already exists"
        elif row["action"] != "skip":
            assert exists, f"{group!r}: {row['page']} does not exist, so it cannot be {row['action']!r}"


def test_notes(written):
    parts = written("MAP_NOTES.md", SECTIONS)
    for path in ("/guides/repotting", "/pots/self-watering"):
        assert path in parts["The gaps"]

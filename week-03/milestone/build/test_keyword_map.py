import csv


def builder(load):
    for name in ("intent.py", "expand.py", "cluster.py", "map_pages.py"):
        load(name)
    return load("keyword_map.py")


def test_groups(load):
    rows = builder(load).build()
    assert len(rows) == 21 and sum(r["searches"] for r in rows) == 69, "21 groups cover all 69 searches"
    assert rows[0]["group"] == "buy houseplants online" and rows[-1]["group"] == "plants for cats and low light"
    assert list(rows[0]) == ["group", "intent", "searches", "low", "high", "pages", "action"]


def test_actions(load):
    rows = builder(load).build()
    by_action = {}
    for row in rows:
        by_action.setdefault(row["action"], []).append(row["group"])
    assert by_action["review"] == ["easy houseplants for beginners", "low light houseplants"]
    assert by_action["gap"] == ["how to repot a houseplant", "plant gifts", "self watering plant pots",
                                "snake plant care", "plants for cats and low light"]
    assert len(by_action["keep"]) == 14


def test_one_row_in_full(load):
    row = next(r for r in builder(load).build() if r["group"] == "low light houseplants")
    q = "https://quillfern.example"
    assert row == {"group": "low light houseplants", "intent": "learn", "searches": 5, "low": 1000, "high": 10000,
                   "pages": f"{q}/guides/low-light-plants {q}/plants/low-light", "action": "review"}


def test_command(load, tmp_path):
    m, out = builder(load), tmp_path / "map.csv"
    assert m.main(["--out", str(out)]) == 0
    with open(out, newline="") as f:
        rows = list(csv.DictReader(f))
    assert rows == [{k: str(v) for k, v in r.items()} for r in m.build()]

from collections import Counter

Q = "https://quillfern.example"


def checker(load):
    for name in ("richdata.py", "stockstate.py", "places.py", "hreflang.py"):
        load(name)
    return load("launch_check.py")


def test_counts_and_order(load):
    areas = [r["area"] for r in checker(load).collect()]
    assert Counter(areas) == {"markup": 10, "stock": 5, "place": 4, "language": 9}
    assert areas == sorted(areas, key=["markup", "stock", "place", "language"].index)


def test_one_row_from_each_area(load):
    rows = [(r["area"], r["where"], r["detail"]) for r in checker(load).collect()]
    for want in [("markup", "snake-plant", "not on the page: price"), ("stock", "/plants/calathea", "should return 200"),
                 ("place", "bristol markup", "hours is different"),
                 ("language", Q + "/us/plants/monstera", f"no return link: {Q}/de/plants/monstera")]:
        assert rows.count(want) == 1, want
    assert rows[0] == ("markup", "aloe", "not on the page: rating")


def test_report_format(load):
    text = checker(load).report([{"area": "place", "where": "leeds profile", "detail": "name is different"}])
    assert text == ("# Launch check\n\n1 to look at: 0 markup, 0 stock, 1 place, 0 language.\n\n"
                    "| Area | Where | Detail |\n|---|---|---|\n| place | leeds profile | name is different |\n")


def test_command(load, capsys):
    m = checker(load)
    assert m.main([]) == 0
    assert capsys.readouterr().out == m.report(m.collect())

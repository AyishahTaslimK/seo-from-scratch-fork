from seolab import read_table

SECTIONS = {"In short": 50, "The work": 0, "Evidence": 80, "Do not change": 50, "What to expect": 60}
MUST = {"/plants/zz-plant", "/plants", "/plants/monstera", "/shops/leeds", "/plant-finder", "product", "category"}


def work(written):
    rows = read_table(written("DEV_BRIEF.md", SECTIONS)["The work"])
    assert len(rows) >= 7, "list at least seven jobs"
    return rows


def test_every_problem_has_a_job(written):
    rows = work(written)
    assert [r["Priority"] for r in rows] == [str(n) for n in range(1, len(rows) + 1)]
    places = [r["Where"] for r in rows]
    assert MUST <= set(places), f"not covered: {sorted(MUST - set(places))}"
    assert len(places) == len(set(places)), "use one row for each place"


def test_a_developer_can_act_on_each_job(written):
    for row in work(written):
        for column in ("What visitors or crawlers get now", "Change", "Done when"):
            assert len(row[column].split()) >= 5, f"priority {row['Priority']}: say more in {column!r}"


def test_finding_unknown_causes_are_not_guessed(written):
    category = next(r for r in work(written) if r["Where"] == "category")
    change = category["Change"].lower()
    assert any(word in change for word in ("find", "record", "measure", "test")), \
        "nothing shows why taps are slow, so finding out why is the job"


def test_evidence_and_promises(written):
    parts = written("DEV_BRIEF.md", SECTIONS)
    evidence = parts["Evidence"].lower()
    assert "field" in evidence or "recorded" in evidence, "say what kind of data this is"
    assert "28" in parts["What to expect"], "how long is the Chrome UX Report's window?"
    everything = " ".join(parts.values()).lower()
    assert "will rank" not in everything and "will improve our rank" not in everything

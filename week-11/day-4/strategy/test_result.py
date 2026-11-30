import re

from seolab import load_json, read_table

SECTIONS = {"The numbers": 0, "Decision": 50, "Why before and after misleads": 50, "Checking early": 50,
            "What we can say": 50}


def test_numbers_match_the_results(written):
    rows = {r.get("Period", "").lower(): r for r in read_table(written("RESULT.md", SECTIONS)["The numbers"])}
    results = load_json("week11/results.json")
    assert set(rows) == {"test", "placebo"}
    for name, row in rows.items():
        want = results[name]
        assert row["Before and after"] == f"{want['before_after']:+}%", name
        assert (row["Effect"], row["Interval"]) == (f"{want['effect']:+}%", f"{want['low']:+}% to {want['high']:+}%"), name


def test_finding_the_plan_says_run_again(written):
    text = written("RESULT.md", SECTIONS)["Decision"].lower()
    assert "run again" in text or "run it again" in text
    assert "0" in text and "5%" in text, "compare the interval with 0, and with the smallest effect worth shipping"


def test_placebo_and_early_looks(written):
    parts = written("RESULT.md", SECTIONS)
    assert "12.7%" in parts["Why before and after misleads"] and "40" in parts["Why before and after misleads"]
    assert "11.7%" in parts["Checking early"] and re.search(r"\b5(\.0)?%", parts["Checking early"])


def test_the_claim_stays_inside_the_test(written):
    text = written("RESULT.md", SECTIONS)["What we can say"]
    assert "-1%" in text and "12%" in text, "give the interval"
    assert re.search(r"cannot|can't|do not know|don't know", text.lower())
    assert not re.search(r"\b(no effect|proves?|proven|guarantees?)\b", text.lower()), \
        "an interval that includes 0 does not show that there is no effect"

import re

from seolab import read_table

SECTIONS = {"The plan": 0, "Decision rule": 50, "Why split pages and not people": 50, "Rules during the test": 60,
            "Safe for Search": 40}
ITEMS = ("Hypothesis", "Unit", "Pages", "Main measure", "Starts", "Length", "Smallest effect worth shipping")


def test_the_plan(written):
    rows = {r.get("Item"): r["Plan"] for r in read_table(written("TEST_PLAN.md", SECTIONS)["The plan"])}
    assert set(rows) == set(ITEMS)
    assert re.search(r"\bpage", rows["Unit"].lower()) and "clicks" in rows["Main measure"].lower()
    assert set(re.findall(r"\d+", rows["Pages"])) == {"80", "70", "35"}, "all pages, then those in the test, then pairs"
    assert "2026-04-20" in rows["Starts"] and "5%" in rows["Smallest effect worth shipping"]
    assert len(re.findall(r"\b(?:4|four)\b", rows["Length"].lower())) >= 2, "how many weeks before, and after?"
    assert "title" in rows["Hypothesis"].lower() and "clicks" in rows["Hypothesis"].lower()


def test_the_rule_covers_every_result(written):
    text = written("TEST_PLAN.md", SECTIONS)["Decision rule"].lower()
    assert all(word in text for word in ("ship", "stop", "run again", "interval", "5%"))


def test_the_rules_stop_people_changing_the_test(written):
    parts = written("TEST_PLAN.md", SECTIONS)
    text = parts["Rules during the test"].lower()
    assert "control" in text and re.search(r"early|every day|each day|every week|look", text)
    assert "cloak" in parts["Safe for Search"].lower(), "what must Googlebot and people both see?"

"""These tests check that your project is complete, and that it agrees with itself. They
cannot see your site. Your instructor checks the evidence and the changes on Friday."""

import re
from datetime import date
from pathlib import Path

from seolab import load_csv, read_table

HERE = Path(__file__).parent
SCOPE = {"Permission": 0, "What the site is for": 30, "Three pages or templates": 0, "Baseline": 0,
         "If there is not enough data": 40}
CASE = {"The problem": 60, "What we chose": 60, "Delivered": 0, "Not known yet": 30, "Re-measure": 0,
        "What this cannot prove": 50, "What I got wrong": 40}
WHAT = {"status", "redirect", "title", "description", "h1", "canonical", "robots", "content", "links", "structured data"}
EMPTY_OK = {"was", "now"}  # a missing canonical, or robots with no rules


def rows(name, least=1):
    found = load_csv(str(HERE / name))
    assert len(found) >= least, f"{name} needs at least {least} row(s)"
    return found


def answers(text, items):
    table = {r.get("Item"): r.get("Answer", "") for r in read_table(text)}
    assert set(items) <= set(table), f"this table needs these items: {', '.join(items)}"
    assert all(table[item] for item in items), "answer every item"
    return table


def words(row, name, least):
    assert len((row[name] or "").split()) >= least, f"{row}: {name!r} needs {least} words or more"


def bullets(text):
    return [line for line in text.splitlines() if line.startswith("- ")]


def test_scope_has_permission_and_three_pages(written):
    parts = written("SCOPE.md", SCOPE)
    table = answers(parts["Permission"], ("Site", "Given by", "Date", "Covers", "Must not change", "Who publishes",
                                          "Emergency contact"))
    assert date.fromisoformat(table["Date"]) <= date.today(), "get permission before you start"
    pages = read_table(parts["Three pages or templates"])
    assert len(pages) == 3 == len({p["Page"] for p in pages}), "choose three different pages or templates"
    for page in pages:
        assert page["Page"].startswith(("/", "template: "))
        words(page, "Evidence that it needs work", 8)


def test_baseline_is_28_days_or_says_there_is_not_enough(written):
    table = answers(written("SCOPE.md", SCOPE)["Baseline"], ("First day", "Last day", "Enough data", "Where it is kept"))
    first, last = date.fromisoformat(table["First day"]), date.fromisoformat(table["Last day"])
    assert (last - first).days == 27, "28 days, including the first and the last"
    assert table["Enough data"].lower() in ("yes", "no")


def test_audit_findings_are_confirmed_by_hand():
    found = rows("AUDIT.csv", 3)
    for row in found:
        assert row["stage"] in ("crawl", "index", "rank", "click"), f"{row['stage']!r} is not one of the four stages"
        assert row["decision"] in ("fix now", "later", "not a fault")
        words(row, "finding", 4)
        words(row, "evidence", 5)
        words(row, "confirmed_by", 4)
    assert sum(r["decision"] == "fix now" for r in found) == 3, "choose three to fix now"


def test_three_changes_have_a_prediction_and_a_way_back():
    found = rows("CHANGES.csv", 3)
    assert len(found) == 3 == len({(r["url"], r["what"]) for r in found}), "plan exactly three different changes"
    for row in found:
        assert row["what"] in WHAT and row["state"] in ("live", "change request")
        assert row["was"] != row["now"], f"{row['url']}: nothing would change"
        assert all(row[name] for name in row if name not in EMPTY_OK), f"{row['url']}: fill in every column"
        for name in ("reason", "prediction", "rollback"):
            words(row, name, 6)
        assert not re.search(r"\b(guarantee\w*|will rank|will increase|will improve)\b", row["prediction"].lower()), \
            "say what you expect and how you will check it. Never promise what Google will do"


def test_delivery_matches_the_changes():
    changes = {(r["url"], r["what"]): r for r in rows("CHANGES.csv", 3)}
    found = rows("DELIVERY.csv", 3)
    assert sorted((r["url"], r["what"]) for r in found) == sorted(changes), "write one row for each change"
    for row in found:
        assert row["result"] in ("delivered", "not delivered")
        if changes[row["url"], row["what"]]["state"] == "change request":
            assert row["result"] == "not delivered", f"{row['url']} is only a change request"
        assert date.fromisoformat(row["checked_on"]) <= date.today(), "you cannot check it in the future"
        words(row, "how", 4)
        words(row, "evidence", 5)
        assert row["side_effects"], "write 'none' only after you have looked"


def test_delivered_and_not_known_yet_are_kept_apart(written):
    parts, delivery = written("CASE_STUDY.md", CASE), rows("DELIVERY.csv", 3)
    done = [r for r in delivery if r["result"] == "delivered"]
    listed = bullets(parts["Delivered"])
    assert len(listed) == len(done), "list each change that is delivered, and nothing else"
    waiting = list(listed)
    for row in done:
        match = next((b for b in waiting if b.startswith(f"- `{row['url']}`") and row["checked_on"] in b), None)
        assert match, f"a 'Delivered' line must start with `{row['url']}`, and give {row['checked_on']}"
        waiting.remove(match)
    assert not re.search(r"\b(rank\w*|clicks?|impressions?|traffic|sales|visitors?|revenue|customers?|conversions?)\b", parts["Delivered"].lower()), \
        "you cannot know this yet, so move it to 'Not known yet'"
    unknown = parts["Not known yet"]
    assert len(bullets(unknown)) >= 3
    assert re.search(r"\b(rank\w*|clicks?|impressions?|index\w*)\b", unknown.lower()), "what will Search do?"
    for row in delivery:
        if row["result"] == "not delivered":
            assert f"`{row['url']}`" in unknown, f"{row['url']} is not delivered, so say what happens next"


def test_the_re_measure_is_booked(written):
    table = answers(written("CASE_STUDY.md", CASE)["Re-measure"], ("Last change live", "Re-measure on", "Compare with", "Owner"))
    done = [r for r in rows("DELIVERY.csv", 3) if r["result"] == "delivered"]
    if not done:
        assert (table["Last change live"], table["Re-measure on"]) == ("not yet", "not yet"), \
            "nothing is live, so there is no date to measure from"
        return
    live, again = date.fromisoformat(table["Last change live"]), date.fromisoformat(table["Re-measure on"])
    assert live <= max(date.fromisoformat(r["checked_on"]) for r in done), "you checked it after it went live"
    assert (again - live).days >= 29, "28 full days must pass. The day it went live is not a full day"


def test_nothing_private_is_in_the_project(written):
    text = "\n".join((HERE / name).read_text(encoding="utf-8") for name in (
        "SCOPE.md", "AUDIT.csv", "CHANGES.csv", "DELIVERY.csv", "CASE_STUDY.md"))
    written("CASE_STUDY.md", CASE)
    assert not re.search(r"[\w.+-]+@[\w-]+\.\w+", text), "remove the email address"
    assert not re.search(r"(?:\+|\b0)\d(?:[ ().-]?\d){8,}", text), "remove the phone number"

import re
from pathlib import Path

from seolab import load_csv

SECTIONS = {"Before": 40, "Launch day": 40, "Rollback": 40, "Watch": 40}
OWNERS = ("(developer)", "(editor)", "(analyst)", "(owner)")
FIXES = {
    "/plants/aloe": ("change", "/shop/aloe"), "/plants/parlour-palm": ("change", "/shop/parlour-palm"),
    "/pots/terracotta": ("change", "/shop/pots/terracotta"), "/guides/watering-tips": ("change", "/care/watering"),
    "/guides/humidity": ("change", "/care/humidity"), "/guides/low-light-plants": ("change", "/care/dark-rooms"),
    "/guides/pets": ("change", "/care/pets"), "/plants/easy": ("change", "/shop/easy"),
    "/old-leeds-shop": ("add", "/shops/leeds"), "/guides/watering-chart": ("ask", ""),
    "/journal/christmas-2023": ("gone", ""), "/winter-show": ("gone", ""), "/trade": ("keep", "/business-orders"),
    "/delivery": ("keep", "/delivery"), "/shops/leeds": ("keep", "/shops/leeds"),
}


def review():
    rows = load_csv(str(Path(__file__).parent / "MOVE_REVIEW.csv"))
    assert len(rows) == len({r["old"] for r in rows}) == 26, "write one row for each of the 26 old paths"
    return {r["old"]: r for r in rows}


def test_every_path_that_people_use_has_a_decision():
    rows = review()
    used = {r["path"] for r in load_csv("week10/old_urls.csv")
            if r["in_sitemap"] == "yes" or any(int(r[c] or 0) for c in ("log_hits", "linking_sites", "clicks"))}
    assert set(rows) == used
    for old, row in rows.items():
        assert len(row["why"].split()) >= 5, f"{old} needs a reason"


def test_each_target_does_the_same_job():
    rows = review()
    rules = {r["old"]: r["new"] for r in load_csv("week10/redirects.csv")}
    mist = rows.pop("/guides/mist")
    assert (mist["decision"], mist["target"]) in {("change", "/care/humidity"), ("ask", "")}
    for old, row in rows.items():
        want = FIXES.get(old, ("keep", rules.get(old)))
        assert (row["decision"], row["target"]) == want, f"open both pages for {old}. Do they do the same job?"


def test_checklist_has_steps_with_owners(written):
    for name, text in written("LAUNCH.md", SECTIONS).items():
        steps = [line for line in text.splitlines() if line.startswith("- ")]
        assert len(steps) >= 4, f"{name} needs at least four steps"
        for step in steps:
            assert step.rstrip(".").endswith(OWNERS), f"who owns this step? {step}"


def test_checklist_covers_the_documented_risks(written):
    parts = {name: text.lower() for name, text in written("LAUNCH.md", SECTIONS).items()}
    assert "sitemap" in parts["Before"] + parts["Launch day"]
    assert "robots.txt" in parts["Before"] + parts["Launch day"], "check for blocks left over from testing"
    assert "change of address" not in parts["Launch day"], "Google says not to use that tool for a move within one site"
    assert re.search(r"one year|1 year|a year|12 months", parts["Watch"]), "how long does Google say to keep redirects?"
    assert all(re.search(rf"\b{day}\b", parts["Watch"]) for day in (1, 7, 28))

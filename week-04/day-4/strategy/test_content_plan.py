import csv
from io import StringIO

from seolab.fakeweb import web2

SECTIONS = {"Old is not the same as wrong": 40, "The six city pages": 70, "Alt text": 50, "Using AI to help": 50}
CITIES = ["/delivery/" + c for c in ("bath", "cardiff", "hull", "norwich", "oxford", "york")]


def rows(source):
    got = {r["page"]: r for r in csv.DictReader(StringIO(source("content_plan.csv")))}
    assert len(got) == 14, "keep all 14 pages"
    blank = [p for p, r in got.items() if r["action"] not in ("keep", "update", "merge", "remove")]
    assert not blank, f"choose an action for {blank}"
    return got


def test_reasons_and_targets(source):
    got = rows(source)
    exists = {u.replace("https://quillfern.example", "") for u in web2().files("quillfern.example")}
    for page, row in got.items():
        assert len(row["reason"].split()) >= 6, f"{page}: what did you see on the page?"
        assert bool(row["target"]) == (row["action"] == "merge"), f"{page}: only 'merge' has a target"
        if row["target"]:
            assert row["target"] in exists and row["target"] != page, f"{page}: {row['target']} cannot take over"
            assert got.get(row["target"], {"action": "keep"})["action"] in ("keep", "update"), \
                f"{page}: its target is going away too"


def test_finding_old_is_not_the_same_as_wrong(source):
    got = rows(source)
    assert got["/journal/bristol-opening"]["action"] in ("keep", "update"), "it is old, and it is still true"
    assert got["/journal/christmas-2023"]["action"] != "keep", "its order date has passed"


def test_copies_claims_and_alt_text(source):
    got = rows(source)
    assert all(got[p]["action"] in ("merge", "remove") for p in CITIES), "only the city name changes"
    assert "merge" in (got["/journal/easy-care"]["action"], got["/blog/best-easy-plants"]["action"]), \
        "these two pages are nearly the same"
    assert got["/plants/lanternleaf"]["action"] in ("update", "remove"), "it has an unsupported safety claim"
    assert got["/plants/parlour-palm"]["action"] == "update", "the page is useful, but its image has no alt text"


def test_plan(written):
    parts = written("CONTENT_PLAN.md", SECTIONS)
    assert "scaled content abuse" in parts["The six city pages"].lower(), "use the policy's current name"

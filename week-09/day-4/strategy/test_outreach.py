import csv
import re
from io import StringIO

from seolab import load_csv

SECTIONS = {"Our own fixes first": 50, "Draft 1": 60, "Draft 2": 60, "Draft 3": 60, "Before anyone sends these": 60}
BROKEN = {"schoolgrowers.example", "bristolgreenspaces.example", "leedsweekend.example", "pottersguild.example",
          "windowsillweekly.example", "gardenradio.example"}


def prospects(source):
    rows = list(csv.DictReader(StringIO(source("prospects.csv"))))
    assert len({r["site"] for r in rows}) == len(rows) == 10, "choose ten different sites"
    return rows


def test_prospects_are_relevant_and_independent(source):
    fine = {r["site"] for r in load_csv("week9/gap.csv") if r["relevant"] == "yes"} | \
        {r["site"] for r in load_csv("week9/sites.csv") if r["relevant"] == "yes" and r["judged"] == "fine"}
    for row in prospects(source):
        assert row["site"] in fine - {"ownersblog.example"}, f"do not choose {row['site']}"
        assert len(row["reason"].split()) >= 8 and len(row["first_step"].split()) >= 6, row["site"]


def test_kinds(source):
    rows = prospects(source)
    kinds = [r["kind"] for r in rows]
    assert set(kinds) <= {"repair", "asset", "story"}
    assert kinds.count("repair") >= 2 and kinds.count("asset") >= 3
    for row in rows:
        assert row["kind"] != "repair" or row["site"] in BROKEN, f"{row['site']} has no broken link to repair"


def test_fix_our_own_pages_first(written):
    text = written("OUTREACH.md", SECTIONS)["Our own fixes first"]
    assert "/old-leeds-shop" in text and "/pots/blue" in text and "chart" in text


def test_finding_a_good_draft_asks_for_nothing_in_return(source, written):
    sites, used = {r["site"] for r in prospects(source)}, set()
    parts = written("OUTREACH.md", SECTIONS)
    for number in (1, 2, 3):
        text = parts[f"Draft {number}"]
        first = re.match(r"\s*To: \[editor\] at (\S+)", text)
        assert first and first[1] in sites, f"draft {number}: begin with 'To: [editor] at ' and a site you chose"
        used.add(first[1])
        assert 60 <= len(text.split()) <= 160, f"draft {number} has {len(text.split())} words"
        assert len(re.findall(r"\[[^\]]+\]", text)) >= 3, f"draft {number}: use [brackets] for what you do not know"
        assert "@" not in text, f"draft {number}: leave out email addresses"
        # A prompt for obvious problems. A person must still read each draft for anything offered.
        bad = re.findall(r"[£$€]|\b(?:do-?\s?follow|followed link|anchor text|link exchange|swap links?|link back|"
                         r"link to you if|use the words?|discount|voucher|commission|fee|compensate|complimentary|"
                         r"gift|paid|pay you|in return|in exchange|offer you|free (?:plant|pot|aloe|monstera|product))\b",
                         text.lower())
        assert not bad, f"draft {number}: do not offer anything or try to control a link ({bad})"
    assert len(used) == 3, "write to three different sites"


def test_the_drafts_stay_unsent(source, written):
    assert "not sent" in source("OUTREACH.md").splitlines()[0].lower(), "keep 'not sent' in the title"
    text = written("OUTREACH.md", SECTIONS)["Before anyone sends these"].lower()
    assert "approve" in text and "stop" in text

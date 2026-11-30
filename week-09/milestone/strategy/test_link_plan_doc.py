from seolab import load_csv, read_table

SECTIONS = {"In short": 60, "What we fix": 0, "Prospects": 0, "What we refuse": 60, "What the flags got wrong": 60,
            "How we will judge this": 60}


def test_the_owner_sees_the_real_profile(written):
    text = written("LINK_PLAN.md", SECTIONS)["In short"]
    assert all(n in text for n in ("212", "180", "19")), "give the links, the largest site's links, and the sites"


def test_our_own_fixes(written):
    rows = read_table(written("LINK_PLAN.md", SECTIONS)["What we fix"])
    assert len(rows) >= 4 and [r["Priority"] for r in rows] == [str(n) for n in range(1, len(rows) + 1)]
    work = " ".join(r["What"] for r in rows).lower()
    for part in ("/old-leeds-shop", "/pots/blue", "/plants/calathea", "paid"):
        assert part in work, f"include {part}"
    for row in rows:
        assert row["Owner"].lower() in ("shop", "developer", "hosting", "seo"), row["Owner"]
        assert all(len(row[c].split()) >= 5 for c in ("What", "Evidence", "Done when")), row["Priority"]


def test_prospects_have_value_for_readers(written):
    rows = read_table(written("LINK_PLAN.md", SECTIONS)["Prospects"])
    fine = {r["site"] for r in load_csv("week9/gap.csv") if r["relevant"] == "yes"} | \
        {r["site"] for r in load_csv("week9/sites.csv") if r["relevant"] == "yes" and r["judged"] == "fine"}
    assert len({r["Site"] for r in rows}) == len(rows) == 5, "choose five different sites"
    for row in rows:
        assert row["Site"] in fine - {"ownersblog.example"}, f"do not choose {row['Site']}"
        assert all(len(row[c].split()) >= 5 for c in ("Value to readers", "Evidence", "First step")), row["Site"]


def test_refusals_name_their_policies(written):
    text = written("LINK_PLAN.md", SECTIONS)["What we refuse"]
    items = [line for line in text.splitlines() if line.strip().startswith(("-", "*", "1", "2", "3", "4"))]
    assert len(items) >= 4
    assert all(policy in text.lower() for policy in ("link spam", "site reputation", "expired domain"))


def test_finding_flags_are_not_verdicts(written):
    text = written("LINK_PLAN.md", SECTIONS)["What the flags got wrong"].lower()
    assert "five" in text or "5" in text, "how many false alarms were there?"
    assert "homestylejournal" in text, "what did the program miss?"


def test_no_promises(written):
    parts = written("LINK_PLAN.md", SECTIONS)
    assert "28" in parts["How we will judge this"] and "90" in parts["How we will judge this"]
    assert "will rank" not in " ".join(parts.values()).lower()

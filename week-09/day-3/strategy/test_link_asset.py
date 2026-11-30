from seolab import load_csv, read_table

SECTIONS = {"What the gap shows": 60, "Our idea": 80, "The evidence": 0, "Who would use it": 0,
            "What would make us stop": 50}


def test_finding_the_most_links_is_not_the_best_prospect(written):
    text = written("LINK_ASSET.md", SECTIONS)["What the gap shows"]
    for site in ("plantdoctors", "rentersathome", "linkhub", "ownersblog"):
        assert site in text, f"explain {site}.example"


def test_missing_evidence_is_not_hidden(written):
    rows = read_table(written("LINK_ASSET.md", SECTIONS)["The evidence"])
    assert len(rows) >= 4
    assert any(r["We have"].lower() == "none" for r in rows), "what do you not have yet?"
    for row in rows:
        assert len(row["Need"].split()) >= 4 and row["We have"] and row["Who checks"], row


def test_the_readers_would_care(written):
    rows = read_table(written("LINK_ASSET.md", SECTIONS)["Who would use it"])
    fine = {r["site"] for r in load_csv("week9/gap.csv") if r["relevant"] == "yes"} | \
        {r["site"] for r in load_csv("week9/sites.csv") if r["relevant"] == "yes" and r["judged"] == "fine"}
    assert len({r["Site"] for r in rows}) >= 3
    for row in rows:
        assert row["Site"] in fine - {"ownersblog.example"}, f"do not choose {row['Site']}"
        assert len(row["Why their readers would care"].split()) >= 8, row["Site"]

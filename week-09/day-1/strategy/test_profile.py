from seolab import read_table

SECTIONS = {"Eight sites": 0, "Links and sites": 60, "The three labels": 60, "What this list cannot show": 50}
WANT = {"windowsillweekly.example": ("3", "earned"), "rootboundforum.example": ("6", "community"),
        "plantpartners.example": ("180", "paid and not marked"), "homestylejournal.example": ("1", "paid and not marked"),
        "gardenradio.example": ("2", "paid and marked"), "accessdaysout.example": ("2", "earned")}


def test_sites(written):
    rows = {r.get("Site"): r for r in read_table(written("PROFILE.md", SECTIONS)["Eight sites"])}
    assert len(rows) >= 8 and set(WANT) <= set(rows), "include at least eight sites, with the six named ones"
    for site, (links, verdict) in WANT.items():
        assert (rows[site]["Links"], rows[site]["Verdict"].lower()) == (links, verdict), f"look at {site} again"
    for site, row in rows.items():
        assert len(row["Why they link"].split()) >= 5, site


def test_finding_one_site_has_most_of_the_links(written):
    text = written("PROFILE.md", SECTIONS)["Links and sites"]
    for number in ("212", "19", "180", "85"):
        assert number in text, f"this section needs {number}"


def test_labels_and_limits(written):
    parts = written("PROFILE.md", SECTIONS)
    assert all(word in parts["The three labels"].lower() for word in ("sponsored", "ugc", "nofollow"))
    assert "sample" in parts["What this list cannot show"].lower()

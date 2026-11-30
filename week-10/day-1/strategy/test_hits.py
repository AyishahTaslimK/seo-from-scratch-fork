from seolab import read_table

SECTIONS = {"Six groups": 0, "In one sentence": 25, "Two traps": 60, "Before we block anyone": 50}
WANT = {"in the saved ranges": ("9", "560", "yes"), "confirmed by DNS": ("2", "80", "yes"),
        "another Google service": ("2", "150", "no"), "does not lead back": ("1", "110", "no"),
        "another domain": ("2", "90", "no"), "no reverse DNS": ("25", "770", "no")}


def test_groups(written):
    rows = {r.get("What we saw"): r for r in read_table(written("HITS.md", SECTIONS)["Six groups"])}
    assert set(rows) == set(WANT), "use exactly these six groups"
    for name, want in WANT.items():
        assert (rows[name]["Addresses"], rows[name]["Requests"], rows[name]["Googlebot?"].lower()) == want, \
            f"look at {name!r} again"


def test_finding_most_of_the_requests_are_not_googlebot(written):
    text = written("HITS.md", SECTIONS)["In one sentence"].replace(",", "")
    assert "1760" in text and "640" in text


def test_traps_and_blocking(written):
    parts = written("HITS.md", SECTIONS)
    assert "googleusercontent" in parts["Two traps"].lower(), "which Google service did you find?"
    assert "forward" in parts["Two traps"].lower(), "say how forward DNS finds a false name"
    assert "80" in parts["Before we block anyone"], "how many real requests are missing from our saved file?"

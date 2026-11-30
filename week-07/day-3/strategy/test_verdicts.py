from seolab import load_csv, read_table

SECTIONS = {"By hand": 40, "The verdicts": 0, "What the average hid": 60, "What this does not promise": 60}
FAILS = {("product", "mobile"): "LCP", ("category", "mobile"): "INP", ("guide", "mobile"): "CLS",
         ("guide", "desktop"): "CLS"}


def test_by_hand(written):
    text = written("VERDICTS.md", SECTIONS)["By hand"].replace(",", "")
    assert "1500" in text and "1875" in text, "give the p75 and the average"


def test_finding_four_of_nine_groups_fail(written):
    rows = {(r.get("Template"), r.get("Device")): r
            for r in read_table(written("VERDICTS.md", SECTIONS)["The verdicts"])}
    assert set(rows) == {(r["template"], r["device"]) for r in load_csv("week7/summary.csv")}, "use all nine rows"
    for key, row in rows.items():
        want = ("too few", "none") if key == ("gift", "mobile") else \
            ("fail", FAILS[key].lower()) if key in FAILS else ("pass", "none")
        assert (row["Verdict"].lower(), row["Problem"].lower()) == want, f"check {key} against the limits"


def test_the_average_hides_the_slow_loads(written):
    text = written("VERDICTS.md", SECTIONS)["What the average hid"].replace(",", "")
    assert "2420" in text and "3904" in text


def test_no_ranking_promise(written):
    text = written("VERDICTS.md", SECTIONS)["What this does not promise"].lower()
    assert "guarantee" in text or "promise" in text
    assert "14" in text, "how many times was the gift page loaded?"

from seolab import load_csv


def row(site, anchor="pots", day="2026-01-01", rel="", n=0):
    return {"source": f"https://{site}.example/{n}", "target": "https://q.example/", "anchor": anchor, "rel": rel,
            "first_seen": day}


def risk(load):
    load("backlinks.py")
    return load("linkrisk.py")


class TestFlags:
    def test_sales_words_are_whole_words(self, load):
        rows = [row("b", "BUY pots"), row("a", "bestow"), row("c", "best pots", rel="sponsored")]
        assert risk(load).flags(rows) == {"b.example": ["sales words"]}, "c marked its link, so it is left out"

    def test_many_links_counts_each_link_once(self, load):
        rows = [row("a", n=1), row("a", n=1), row("a", n=2), row("b", n=1), row("b", n=2), row("b", n=3)]
        assert risk(load).flags(rows, many_links=3) == {"b.example": ["many links"]}

    def test_same_day_counts_sites_and_not_links(self, load):
        m = risk(load)
        one_site = [row("a", n=n) for n in range(5)]
        assert m.flags(one_site) == {}
        five = [row(s, "Best pots " if s == "e" else "best pots") for s in "edcba"]
        assert m.flags(five) == {f"{s}.example": ["sales words", "same day and words"] for s in "abcde"}
        assert list(m.flags(five)) == [f"{s}.example" for s in "abcde"]
        assert m.flags([row(s, day=f"2026-01-0{i}") for i, s in enumerate("abcde", 1)]) == {}


def test_review(load):
    judged = {"d": "fine", "c": "problem", "b": "fine", "a": "problem"}
    assert risk(load).review({"b": ["x"], "a": ["x"], "unknown": ["x"]}, judged) == {
        "right": ["a"], "false_alarm": ["b"], "missed": ["c"]}


def test_finding_half_of_the_flags_are_false_alarms(load):
    m = risk(load)
    site = load("backlinks.py").site
    judged = {site("https://" + r["site"]): r["judged"] for r in load_csv("week9/sites.csv")}
    flagged = m.flags(load_csv("week9/backlinks.csv"))
    result = m.review(flagged, judged)
    assert {name: len(sites) for name, sites in result.items()} == {"right": 5, "false_alarm": 5, "missed": 1}
    assert all(flagged[s] == ["same day and words"] for s in result["false_alarm"]), \
        "five classes did the same project on the same day. Nobody paid them"
    assert result["missed"] == ["homestylejournal.example"], "the paid link with natural words looks normal"

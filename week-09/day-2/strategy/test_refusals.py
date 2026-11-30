from seolab import read_table

SECTIONS = {"The decisions": 0, "The replies": 0, "The free plant": 50, "Flags are not proof": 80}
WANT = {"A": ("refuse", "link spam"), "B": ("accept if marked", "link spam"), "C": ("refuse", "link spam"),
        "D": ("refuse", "site reputation"), "E": ("refuse", "expired domain"), "F": ("accept", "none")}


def test_finding_six_offers_need_three_kinds_of_answer(written):
    rows = {r.get("Offer"): r for r in read_table(written("REFUSALS.md", SECTIONS)["The decisions"])}
    assert set(rows) == set(WANT), "one row for each offer, A to F"
    for offer, want in WANT.items():
        assert (rows[offer]["Decision"].lower(), rows[offer]["Policy"].lower()) == want, f"read offer {offer} again"
        assert len(rows[offer]["Why"].split()) >= 8, offer


def test_replies(written):
    text = "\n" + written("REFUSALS.md", SECTIONS)["The replies"]
    for offer in "ABCDE":
        assert f"\n### {offer}\n" in text, f"write a reply to offer {offer}"
        reply = text.split(f"\n### {offer}\n", 1)[1].split("\n### ")[0]
        assert len(reply.split()) >= 25, f"your reply to {offer} needs 25 words or more"
        if offer == "B":
            assert "sponsored" in reply.lower(), "how should they mark the link?"
    assert "\n### F\n" not in text, "offer F needs no refusal"


def test_limits(written):
    text = written("REFUSALS.md", SECTIONS)["Flags are not proof"].lower()
    assert "school" in text or "class" in text
    assert "homestylejournal" in text and "disavow" in text and "manual action" in text

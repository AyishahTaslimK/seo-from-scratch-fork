from seolab import read_table

SECTIONS = {"The four requests": 0, "The one that is easy to confuse": 60, "Writing C correctly": 50,
            "Canonicals are not controls": 60}
WANT = {"A": ("google-extended", "robots.txt"), "B": ("search generative ai control", "search console"),
        "C": ("data-nosnippet", "html"), "D": ("noindex", "")}


def test_finding_four_requests_need_four_controls(written):
    rows = {r.get("Request"): r for r in read_table(written("CONTROLS.md", SECTIONS)["The four requests"])}
    assert set(rows) == set(WANT), "one row each for A, B, C and D"
    for request, (control, where) in WANT.items():
        assert rows[request]["Control"].lower() == control, f"read request {request} again"
        assert rows[request]["Where to set it"] and where in rows[request]["Where to set it"].lower(), request
        assert len(rows[request]["Cost"].split()) >= 6, f"what does {request} cost, or not do?"
    d = rows["D"]["Where to set it"].lower()
    assert "robots.txt" not in d and ("meta" in d or "header" in d), "Google does not support noindex in robots.txt"


def test_explanations(written):
    parts = written("CONTROLS.md", SECTIONS)
    text = parts["Writing C correctly"].lower()
    assert all(tag in text for tag in ("span", "div", "section")), "name the three elements it works on"
    assert "train" in parts["The one that is easy to confuse"].lower()
    assert "monstera-xl" in parts["Canonicals are not controls"]

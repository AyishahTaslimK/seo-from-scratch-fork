from seolab import read_table

SECTIONS = {"The controls": 0, "Blocked is not hidden": 60, "Private needs a lock": 50}
CONTROLS = {"/trade": "noindex", "/wholesale": "login", "/staging/home": "login", "/basket": "robots.txt",
            "/guides/repotting": "none", "/plants/peace-lily": "none", "/catalogue": "404 or 410",
            "/guides/care-sheet": "noindex"}


def table(written):
    return {r.get("Page"): r for r in read_table(written("BLOCKING.md", SECTIONS)["The controls"])}


def test_finding_each_need_has_its_own_control(written):
    rows = table(written)
    wrong = [p for p, control in CONTROLS.items() if rows.get(p, {}).get("Control", "").lower() != control]
    assert not wrong, f"read what the owner wants again: {wrong}"
    assert len(rows) == 8


def test_reasons(written):
    rows = table(written)
    assert rows, "the table is empty"
    for page, row in rows.items():
        assert len(row["Now"].split()) >= 3 and len(row["Why"].split()) >= 6, f"say more about {page}"


def test_explanations(written):
    parts = written("BLOCKING.md", SECTIONS)
    assert "noindex" in parts["Blocked is not hidden"] and "crawl" in parts["Blocked is not hidden"].lower()
    lock = parts["Private needs a lock"].lower()
    assert "login" in lock or "sign in" in lock or "password" in lock

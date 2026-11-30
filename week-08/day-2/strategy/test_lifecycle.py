from seolab import read_table

SECTIONS = {"Five situations": 0, "What is wrong now": 0, "Ask before removing": 60, "Choosing between variants": 50}
WANT = {"in_stock": ("200", "instock"), "back_soon": ("200", "outofstock"), "replaced": ("301", "none"),
        "gone": ("404 or 410", "none"), "variants": ("200", "productgroup")}


def test_five_situations(written):
    rows = {r.get("Situation"): r for r in read_table(written("LIFECYCLE.md", SECTIONS)["Five situations"])}
    assert set(rows) == set(WANT)
    for name, (status, markup) in WANT.items():
        assert (rows[name]["Status"], rows[name]["Markup"].lower()) == (status, markup), name
        assert len(rows[name]["Page"].split()) >= 5, name


def test_finding_five_of_ten_products_have_a_problem(written):
    rows = {r.get("Page"): r for r in read_table(written("LIFECYCLE.md", SECTIONS)["What is wrong now"])}
    assert set(rows) == {"/plants/snake-plant", "/plants/zz-plant", "/plants/calathea", "/pots/blue", "/plants/orchid"}
    for page, row in rows.items():
        assert len(row["Problem"].split()) >= 4 and len(row["Fix"].split()) >= 4, page
    assert "/pots/glazed" in rows["/pots/blue"]["Fix"]


def test_explanations(written):
    parts = written("LIFECYCLE.md", SECTIONS)
    assert "calathea" in parts["Ask before removing"].lower()
    assert "url" in parts["Choosing between variants"].lower()

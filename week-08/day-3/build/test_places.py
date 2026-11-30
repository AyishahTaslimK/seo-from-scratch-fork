import pytest

from seolab import load_csv


def test_text(load):
    clean = load("places.py").clean_text
    assert clean(" 8, Mossgate RD.,  Bristol") == "8 mossgate road bristol"
    assert clean("Pots & Plants") == "pots and plants"
    assert clean("Bird Street") == "bird street", "only change the whole word 'rd'"


@pytest.mark.parametrize("text", ["0113 496 0123", "+44 113 496 0123", "+44 (0)113 496 0123", "(0113) 496-0123",
                                  "+441134960123"])
def test_one_phone_number_many_ways(load, text):
    assert load("places.py").clean_phone(text) == "01134960123"


def test_hours(load):
    assert load("places.py").clean_hours("Tu-Su 10:00 – 17:00") == "tu-su10:00-17:00"


def test_differences_compare_each_shop_with_its_owner(load):
    row = lambda shop, source, **k: {"shop": shop, "source": source, "name": "N", "address": "A", "phone": "0113",
                                     "hours": "Mo", **k}
    rows = [row("b", "site", name="n"), row("a", "owner"), row("b", "owner"), row("a", "site", hours="Tu", name="X")]
    m = load("places.py")
    assert m.differences(rows) == [("a", "site", "name"), ("a", "site", "hours")], "an owner row may come later"
    assert m.differences(rows, cleaned=False)[0] == ("b", "site", "name")


def test_finding_18_differences_are_really_four(load):
    m, rows = load("places.py"), load_csv("week8/places.csv")
    assert len(m.differences(rows, cleaned=False)) == 18
    assert m.differences(rows) == [("leeds", "profile", "name"), ("leeds", "directory", "phone"),
                                   ("bristol", "markup", "hours"), ("bristol", "directory", "address")], \
        "each of these could mislead a customer. The other 14 are only different ways to write the same thing"

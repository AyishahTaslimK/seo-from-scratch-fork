import pytest

from seolab import read_table
from seolab.markup_check import problems

SECTIONS = {"The real differences": 0, "What we can change": 70, "Our review rules": 80, "The profile's name": 40}


@pytest.mark.parametrize("path,name", [("/shops/leeds", "leeds.html"), ("/shops/bristol", "bristol.html")])
def test_shop_page(source, path, name):
    assert problems(path, source(name)) == []


def test_finding_only_four_differences_are_real(written):
    rows = read_table(written("LOCAL_PLAN.md", SECTIONS)["The real differences"])
    assert sorted((r["Shop"].lower(), r["Source"].lower(), r["Field"].lower()) for r in rows) == [
        ("bristol", "directory", "address"), ("bristol", "markup", "hours"), ("leeds", "directory", "phone"),
        ("leeds", "profile", "name")], "a different way to write the same thing is not a real difference"
    for row in rows:
        assert len(row["Harm"].split()) >= 4 and len(row["Fix"].split()) >= 4, row


def test_local_results(written):
    text = written("LOCAL_PLAN.md", SECTIONS)["What we can change"].lower()
    assert all(word in text for word in ("relevance", "distance", "popularity"))
    assert "pay" in text


def test_review_rules(written):
    text = written("LOCAL_PLAN.md", SECTIONS)["Our review rules"]
    rules = [line for line in text.splitlines() if line.strip()[:1] in "-*123456789" and line.strip()]
    assert len(rules) >= 5, "write at least five rules, as a list"
    lower = text.lower()
    assert "discount" in lower and "staff" in lower, "say what you will not offer, and who must not write a review"

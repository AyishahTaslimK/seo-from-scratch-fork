import pytest

from seolab.markup_check import problems

SECTIONS = {"Valid is not true": 60, "Ratings we may not use": 60, "A feature that has gone": 60}


@pytest.mark.parametrize("path,name", [("/plants/monstera", "monstera.html"), ("/pots/terracotta", "terracotta.html")])
def test_markup_matches_the_page_and_the_facts(source, path, name):
    assert problems(path, source(name)) == []


def test_finding_complete_markup_can_mislead(written):
    text = written("MARKUP_NOTES.md", SECTIONS)["Valid is not true"]
    assert "19" in text and "24" in text, "give both prices"


def test_ratings_and_retired_features(written):
    parts = written("MARKUP_NOTES.md", SECTIONS)
    ratings = parts["Ratings we may not use"]
    assert "4.9" in ratings and "4.8" in ratings, "the two ratings have different problems"
    assert "2026" in parts["A feature that has gone"], "when did it go?"

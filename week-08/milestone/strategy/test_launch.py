import csv
from io import StringIO

import pytest

from seolab import read_table
from seolab.markup_check import problems

Q = "https://quillfern.example"
SECTIONS = {"In short": 50, "Before launch": 0, "What would stop it": 60, "After launch": 60}
TARGETS = {"en-GB": Q + "/plants/cast-iron-plant", "de": Q + "/de/plants/cast-iron-plant",
           "x-default": Q + "/plants/cast-iron-plant"}
OWNERS = {"developer", "shop", "translator", "legal", "seo"}


@pytest.mark.parametrize("path,name", [("/plants/cast-iron-plant", "product.html"), ("/shops/bristol", "shop.html")])
def test_pages(source, path, name):
    assert problems(path, source(name)) == []


def test_language_map(source):
    rows = list(csv.DictReader(StringIO(source("hreflang_map.csv"))))
    assert sorted((r["page"], r["code"], r["url"]) for r in rows) == sorted(
        (TARGETS[page], code, url) for page in ("en-GB", "de") for code, url in TARGETS.items())


def test_finding_passing_checks_is_not_the_same_as_ready(written):
    rows = read_table(written("LAUNCH.md", SECTIONS)["Before launch"])
    assert len(rows) >= 8, "list at least eight checks"
    assert {r["Owner"].lower() for r in rows} == OWNERS, "each owner needs at least one check"
    for row in rows:
        assert row["State"].lower() in ("done", "open"), row
        assert len(row["Check"].split()) >= 4 and len(row["Evidence"].split()) >= 4, row
    assert sum(r["State"].lower() == "open" for r in rows) >= 3
    for owner in ("translator", "legal"):
        assert all(r["State"].lower() == "open" for r in rows if r["Owner"].lower() == owner), \
            f"nobody has done the {owner} checks yet"


def test_after_launch(written):
    text = written("LAUNCH.md", SECTIONS)["After launch"].lower()
    assert "28" in text and "guarantee" in text

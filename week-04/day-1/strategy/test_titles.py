import csv
import re
from io import StringIO

from bs4 import BeautifulSoup

from seolab.bench import words
from seolab.check_page import facts_for, unsupported
from seolab.fakeweb import web2

SECTIONS = {"What I changed": 60, "What I left out": 40, "What I cannot control": 50}
TOPIC = {"/guides/watering": "water", "/shops/leeds": "leeds", "/plants/aloe": "aloe",
         "/plants/golden-pothos": "pothos", "/plants/spider-plant": "spider", "/plants/parlour-palm": "palm",
         "/pots/hanging-planter": "planter", "/pots/terracotta": "terracotta", "/delivery": "delivery",
         "/guides/humidity": "humidity"}


def rows(source):
    got = {r["page"]: r for r in csv.DictReader(StringIO(source("titles.csv")))}
    assert set(got) == set(TOPIC), "keep the same ten pages"
    assert all(r["title"] and r["description"] for r in got.values()), "every page needs a title and a description"
    return got


def test_each_title_says_what_the_page_is(source):
    for page, row in rows(source).items():
        assert words(TOPIC[page])[0] in words(row["title"]), f"{page}: say what the page is about"
        assert 10 <= len(row["title"]) <= 70, f"{page}: use 10 to 70 characters"


def test_descriptions_are_useful_and_short(source):
    for page, row in rows(source).items():
        assert 10 <= len(row["description"].split()) <= 35, f"{page}: use 10 to 35 words"
        assert row["description"].lower() != row["title"].lower()


def test_nothing_is_repeated(source):
    got = rows(source).values()
    for column in ("title", "description"):
        assert len({r[column].lower() for r in got}) == 10, f"each {column} should fit only its own page"


def test_every_claim_is_on_the_page_or_in_its_facts(source):
    for page, row in rows(source).items():
        html = web2().fetch("https://quillfern.example" + page).text
        known = facts_for(page) + [BeautifulSoup(html, "html.parser").get_text(" ")]
        found = unsupported(f"<main><p>{row['title']}.</p><p>{row['description']}</p></main>", known)
        assert not found, f"{page}: no fact supports {found}"


def test_notes(written):
    text = written("TITLE_NOTES.md", SECTIONS)["What I cannot control"].lower()
    assert "google" in text and re.search(r"heading|page's text|text on the page|content", text)

import csv
from io import StringIO

from bs4 import BeautifulSoup

from seolab import load_json
from seolab.bench import words
from seolab.fakeweb import web2

Q = "https://quillfern.example"
SECTIONS = {"How I chose": 60, "A link I rejected": 40, "Words that work": 60}
VAGUE = {"click here", "read more", "learn more", "see product", "more plants", "more", "here"}


def rows(source):
    got = list(csv.DictReader(StringIO(source("link_plan.csv"))))
    assert len({(r["source"], r["target"]) for r in got}) == len(got) == 10, "plan ten different links"
    return got


def test_finding_pages_with_no_way_in_get_a_link(source):
    missing = {"/pots/self-watering", "/guides/humidity", "/guides/winter-care", "/guides/pets"} - \
        {r["target"] for r in rows(source)}
    assert not missing, f"these still need a link: {sorted(missing)}"


def test_both_ends_are_worth_using(source):
    want, web = load_json("week6/repair.json"), web2()
    closed = set(want["redirects"]) | set(want["gone"]) | set(want["login"])
    for row in rows(source):
        for end in ("source", "target"):
            assert web.fetch(Q + row[end]).status == 200 and row[end] not in closed, f"do not use {row[end]}"
        assert row["source"] != row["target"]


def test_each_link_says_where_it_goes(source):
    for row in rows(source):
        soup = BeautifulSoup(web2().fetch(Q + row["target"]).text, "html.parser")
        heading = "Aloe vera plant" if row["target"] == "/plants/aloe" else soup.h1.get_text()
        assert 2 <= len(row["anchor"].split()) <= 8 and row["anchor"].lower() not in VAGUE, row["anchor"]
        assert set(words(row["anchor"])) & set(words(heading)), f"{row['anchor']!r} does not describe {row['target']}"
        assert len(row["reason"].split()) >= 6, f"who needs the link to {row['target']}, and why?"


def test_each_link_is_new_or_clearer(source):
    for row in rows(source):
        main = BeautifulSoup(web2().fetch(Q + row["source"]).text, "html.parser").main
        now = {a.get_text(" ", strip=True).lower() for a in main.find_all("a", href=row["target"])}
        assert not now - VAGUE - {""}, f"{row['source']} already has a clear link to {row['target']}"


def test_notes(written):
    written("LINK_NOTES.md", SECTIONS)

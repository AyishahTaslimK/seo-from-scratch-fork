import csv
from io import StringIO

import pytest
from bs4 import BeautifulSoup

from seolab import load_csv
from seolab.check_page import FACTS, problems

SECTIONS = {"Why this matters": 60, "The name trap": 50, "What the checker cannot see": 40}
PLANTS = load_csv(str(FACTS / "pet_safety.csv"))


@pytest.mark.parametrize("path,name", [("/guides/watering", "watering.html"), ("/guides/pets", "pets.html")])
def test_the_page_answers_its_reader_with_supported_facts(source, path, name):
    html = source(name)
    assert problems(path, html) == []
    soup = BeautifulSoup(html, "html.parser")
    assert soup.find("link", rel="canonical")["href"] == "https://quillfern.example" + path, "keep the canonical link"
    assert len(soup.nav.find_all("a")) == 6 and len(soup.find_all("h1")) == 1
    assert soup.find("meta", attrs={"name": "description"}), "give the page a description"


def test_the_pets_page_gives_its_source_and_its_limits(source):
    html = source("pets.html")
    text = BeautifulSoup(html, "html.parser").get_text(" ")
    assert "ASPCA" in text and "2026-11-30" in text and "aspca.org" in html, "name, date and link the source"
    assert "vet" in text.lower()
    for plant in PLANTS:
        if plant["aspca_name"] and plant["quillfern_name"].lower() in text.lower():
            assert plant["scientific_name"] in text, f"give the scientific name of {plant['quillfern_name']}"


def test_finding_every_claim_has_a_fact(source):
    rows = list(csv.DictReader(StringIO(source("claims.csv"))))
    assert len(rows) >= 8, "write down at least eight claims"
    facts = {r["id"]: r["page"] for r in load_csv(str(FACTS / "business.csv"))}
    listed = {p["scientific_name"] for p in PLANTS if p["aspca_name"]}
    for row in rows:
        assert len(row["claim"].split()) >= 5, row
        pet_fact = row["page"] == "/guides/pets" and row["fact"] in listed
        assert pet_fact or facts.get(row["fact"]) in ("*", row["page"]), \
            f"{row['fact']!r} does not support a claim on {row['page']}"
    for page in ("/guides/watering", "/guides/pets"):
        assert sum(r["page"] == page for r in rows) >= 3, f"write down at least three claims for {page}"


def test_notes(written):
    text = written("CLAIM_NOTES.md", SECTIONS)["The name trap"]
    assert any(n in text for n in ("Ficus", "Philodendron", "Peperomia")), "use the scientific names"

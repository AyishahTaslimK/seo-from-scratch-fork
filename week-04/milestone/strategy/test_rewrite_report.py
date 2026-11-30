import pytest
from bs4 import BeautifulSoup

from seolab import read_table
from seolab.check_page import problems

SECTIONS = {"The results": 0, "What changed for the reader": 70, "What the bench says, and does not": 80,
            "Before we publish": 60}
PAGES = {"/guides/watering": "watering.html", "/shops/leeds": "leeds.html", "/plants/aloe": "aloe.html",
         "/plants/easy": "easy.html", "/guides/pets": "pets.html"}


@pytest.mark.parametrize("path,name", PAGES.items())
def test_page(source, path, name):
    html = source(name)
    assert problems(path, html) == []
    soup = BeautifulSoup(html, "html.parser")
    assert soup.find("link", rel="canonical")["href"] == "https://quillfern.example" + path
    assert len(soup.nav.find_all("a")) == 6 and len(soup.find_all("h1")) == 1
    assert soup.find("meta", attrs={"name": "description"})["content"].strip()
    assert soup.title.get_text() not in ("Guide 4 | Quillfern", "Store 2 | Quillfern", "Quillfern | Shop")


def test_the_pets_page_gives_its_source(source):
    html = source("pets.html")
    assert "ASPCA" in html and "aspca.org" in html and "2026-11-30" in html and "vet" in html.lower()


def test_the_beginners_page_still_links_to_its_plants(source):
    links = {a["href"] for a in BeautifulSoup(source("easy.html"), "html.parser").main.find_all("a", href=True)}
    assert {"/plants/snake-plant", "/plants/golden-pothos", "/plants/spider-plant"} <= links
    assert "/guides/pets" in links, "two of these plants are listed as toxic to pets, so link to that page"


def test_results_match_your_pages(load, written):
    table = read_table(written("REWRITE_REPORT.md", SECTIONS)["The results"])
    got = {r["Page"]: (r["Answered before"], r["Answered after"], r["Position before"], r["Position after"])
           for r in table}
    assert got == {p: tuple(map(str, v)) for p, v in load("compare_pages.py").compare().items()}


def test_the_bench_is_not_google(written):
    parts = written("REWRITE_REPORT.md", SECTIONS)
    text = parts["What the bench says, and does not"].lower()
    assert "google" in text and "stuff" in text
    assert "will rank" not in " ".join(parts.values()).lower()

from bs4 import BeautifulSoup

from seolab import DATA, load_csv
from seolab.check_page import FACTS
from seolab.fakeweb import web2

Q = "https://quillfern.example"


def main_text(html):
    return BeautifulSoup(html, "html.parser").find("main").get_text(" ", strip=True)


def test_numbers(load):
    assert load("claims.py").numbers("1,200 pots, 2.5 cm, £14 for two.") == {"1200", "2.5", "14"}


def test_risky_words_are_whole_words(load):
    m = load("claims.py")
    assert m.risky_words("SAFE, safer, safely. The best!") == ["best", "safe"]
    assert m.risky_words("It is non-toxic.") == ["non-toxic"], "this is the opposite of 'toxic'"
    assert m.risky_words("Step-free access.") == []


def test_allowed_facts(load):
    rows = [{"page": "*", "fact": "a"}, {"page": "/x", "fact": "b"}, {"page": "/y", "fact": "c"}]
    assert load("claims.py").allowed_facts(rows, "/x") == ["a", "b"], "a fact for another page is not allowed here"


def test_check(load):
    m = load("claims.py")
    assert m.check("10 pots for £9, free and safe.", ["Pots cost £9.", "Delivery is free."]) == {
        "numbers": ["10"], "words": ["safe"]}
    assert m.check("Only 12 or 3 left.", []) == {"numbers": ["3", "12"], "words": []}


def test_finding_it_catches_invented_claims_flags_an_honest_one_and_misses_a_false_one(load):
    m = load("claims.py")
    rows = load_csv(str(FACTS / "business.csv"))

    def found(path, text):
        return m.check(text, m.allowed_facts(rows, path))

    stuffed = main_text((DATA / "week4/watering_stuffed.html").read_text(encoding="utf-8"))
    assert found("/guides/watering", stuffed) == {"numbers": ["7", "100"], "words": ["best", "guaranteed"]}
    lanternleaf = main_text(web2().fetch(Q + "/plants/lanternleaf").text)
    assert found("/plants/lanternleaf", lanternleaf) == {
        "numbers": ["15", "26", "90"], "words": ["best", "guaranteed", "safe"]}, \
        "£26 may be the real price. It is flagged because no fact says so: ask, do not delete"
    pets = main_text(web2().fetch(Q + "/guides/pets").text)
    assert found("/guides/pets", pets)["words"] == ["safe"], \
        "'This page does not say which plants are safe' is honest, and it is still flagged"
    assert found("/shops/leeds", "The Leeds shop opens at 5 and closes at 10.") == {"numbers": [], "words": []}, \
        "both numbers are in the facts, but the sentence is false. Only a person would notice"

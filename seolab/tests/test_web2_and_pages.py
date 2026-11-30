import pytest

from seolab import DATA, load_json
from seolab.bench import Bench
from seolab.check_page import pet_errors, problems, repeats, unsupported
from seolab.fakeweb import FakeWeb, web2

Q = "https://quillfern.example"


@pytest.fixture(scope="module")
def bench2():
    return Bench(web2())


def test_weeks_1_to_3_never_see_the_new_pages():
    assert len(FakeWeb().files("quillfern.example")) == 37
    assert FakeWeb().fetch(Q + "/journal").status == 404
    assert len(web2().files("quillfern.example")) == 64


def test_your_files_win_and_cannot_lead_outside_the_site(tmp_path):
    page = tmp_path / "quillfern.example" / "guides" / "watering.html"
    page.parent.mkdir(parents=True)
    page.write_text("mine")
    (tmp_path / "secret.html").write_text("secret")
    web = web2(tmp_path)
    assert web.fetch(Q + "/guides/watering").text == "mine"
    assert "Monstera" in web.fetch(Q + "/plants/monstera").text
    assert web.fetch(Q + "/../secret").status == 404


def test_every_loss_in_web2_is_planted(bench2):
    lost = {u[len(Q):] for u in bench2.web.files("quillfern.example") if not bench2.page(u)["indexed"]}
    assert lost == {
        "/guides/winter-care", "/pots/self-watering",
        "/guides/repotting", "/guides/reviving-dry-plants", "/basket", "/trade", "/wholesale", "/staging/home",
        "/plants/peace-lily", "/plants/zz-plant", "/plants/monstera-xl", "/guides/care-sheet",
        "/plants/fiddle-leaf-fig", "/plants/monstera-large", "/plants/pothos-pair", "/plants/pothos-set",
        "/plants/page-2", "/plants/page-3", "/pots/glazed", "/guides/old-watering",
        "/plants/string-of-pearls", "/plants/gift-bundle"}
    assert all(r["indexed"] for u, r in bench2.records.items() if not u.startswith(Q))


@pytest.mark.parametrize("sentence,ok", [
    ("The ASPCA lists monstera as toxic to cats and dogs.", True),
    ("The ASPCA lists the spider plant as non-toxic to cats and dogs.", True),
    ("The monstera is non-toxic.", False),
    ("The spider plant is toxic.", False),
    ("The spider plant is safe for cats.", False),                       # more than the source says
    ("Our ZZ plant is non-toxic.", False),                               # no entry, so no claim
    ("The rubber plant is toxic.", False),                               # only other species are listed
    ("The fiddle leaf fig is poisonous.", False),                        # "Fiddle-Leaf" is a Philodendron
    ("We found no entry for our ZZ plant, so ask a vet.", True),
    ("Monstera is toxic and the spider plant is non-toxic.", False),     # too easy to misread
    ("It is safe for cats.", False),                                     # names no plant, but means one
    ("A pet-friendly choice.", False),
    ("Are houseplants safe for cats?", True),
    ("Non-toxic does not mean safe for your cat.", True),
])
def test_pet_claims(sentence, ok):
    assert (pet_errors(f"<main><p>{sentence}</p></main>") == []) is ok


@pytest.mark.parametrize("html", [
    "<p>These are non-toxic to cats:</p><ul><li>Monstera</li></ul>",
    "<h2>Non-toxic plants</h2><ul><li>Golden pothos</li></ul>",
    "<table><tr><td>Monstera</td><td>non-toxic</td></tr></table>",
    "<div>Monstera is non-toxic.</div>",
])
def test_a_claim_cannot_hide_between_two_tags(html):
    assert pet_errors(f"<main>{html}</main>")


def test_repeats_finds_the_stuffed_page_and_no_ordinary_one(bench2):
    assert repeats((DATA / "week4/watering_stuffed.html").read_text(encoding="utf-8"))
    flagged = [u for u, r in bench2.records.items() if r["status"] == 200 and repeats(bench2.web.fetch(u).text)]
    assert flagged == []


def test_a_supported_list_passes():
    assert pet_errors("<main><p>The ASPCA lists these as non-toxic to cats and dogs:</p>"
                      "<ul><li>Spider plant</li><li>Calathea</li></ul></main>") == []


def test_titles_descriptions_and_alt_text_are_checked_too():
    html = '<title>Best shop</title><meta name="description" content="Only 3 left"><img alt="Guaranteed">'
    assert unsupported(html, ["nothing"]) == ["3", "best", "guaranteed"]


def test_every_brief_starts_unfinished_and_has_five_questions():
    for path, brief in load_json("week4/briefs.json").items():
        assert len(brief["questions"]) == 5
        assert problems(path, web2().fetch(Q + path).text), path

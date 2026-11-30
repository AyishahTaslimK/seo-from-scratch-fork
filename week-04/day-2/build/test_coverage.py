from seolab import DATA, load_json
from seolab.bench import Bench
from seolab.fakeweb import web2

Q = "https://quillfern.example"
WHEN = {"ask": "When?", "options": [["water", "soil", "dry"], ["finger", "dry"]]}
PAGE = ("<nav><p>Water dry soil.</p></nav><main><h1>Care</h1><p>Is the soil dry? Water it!</p>"
        "<ul><li>Use a finger.</li><li>Water when the soils are dry.</li></ul></main>")


def test_sentences_come_from_the_main_text_in_order(load):
    assert load("coverage.py").sentences(PAGE) == [
        "Is the soil dry?", "Water it!", "Use a finger.", "Water when the soils are dry."]
    assert load("coverage.py").sentences("<p>No main here. Two sentences.</p>") == ["No main here.", "Two sentences."]


class TestAnswer:
    def test_one_sentence_needs_every_word(self, load):
        m = load("coverage.py")
        assert m.answer(PAGE, WHEN) == "Water when the soils are dry.", "'soils' counts as 'soil': use words()"
        assert m.answer("<main><p>Water it. The soil is dry.</p></main>", WHEN) is None

    def test_any_option_will_do(self, load):
        assert load("coverage.py").answer("<main><p>Dry on your finger.</p></main>", WHEN)

    def test_a_question_is_not_an_answer(self, load):
        assert load("coverage.py").answer("<main><p>Do you water when soil is dry?</p></main>", WHEN) is None


def test_coverage_and_words_before(load):
    m = load("coverage.py")
    other = {"ask": "Where?", "options": [["window"]]}
    assert m.coverage(PAGE, [WHEN, other]) == {"answered": ["When?"], "missing": ["Where?"]}
    assert m.words_before(PAGE, WHEN) == 9
    assert m.words_before(PAGE, other) is None


def test_finding_the_stuffed_page_wins_on_the_bench_and_answers_nothing(load, tmp_path):
    m = load("coverage.py")
    brief = load_json("week4/briefs.json")["/guides/watering"]
    url, stuffed = Q + "/guides/watering", (DATA / "week4/watering_stuffed.html").read_text(encoding="utf-8")
    current = web2().fetch(url).text
    assert [len(m.coverage(html, brief["questions"])["answered"]) for html in (current, stuffed)] == [4, 0]

    page = tmp_path / "quillfern.example/guides/watering.html"
    page.parent.mkdir(parents=True)
    page.write_text(stuffed, encoding="utf-8")
    positions = [Bench(web).position(brief["search"], url) for web in (web2(), web2(tmp_path))]
    assert positions == [3, 1], "it repeats the search, so the bench likes it. That makes it spam, not useful"

import csv
from io import StringIO

SECTIONS = {"How I decided": 60, "The mixed searches": 60, "Where words mislead": 40}
LABELS = {
    "learn": [
        "cat friendly plants", "houseplants safe for cats", "how often to water a monstera",
        "how often to water houseplants", "humidity for houseplants", "indoor plants no sunlight",
        "monstera light needs", "non toxic indoor plants", "overwatered plant", "pet safe houseplants",
        "plants for cats and low light", "plants for north facing room", "root bound plant",
        "signs of overwatering", "watering schedule for houseplants", "when to water indoor plants",
        "why are my plant leaves turning yellow",
    ],
    "buy": [
        "buy houseplants online", "buy monstera", "buy snake plant", "indoor plant delivery",
        "indoor plant pots", "large monstera plant", "new home plant gift", "order indoor plants",
        "plant pots", "plant pots with drainage", "self watering plant pots", "self watering planter",
    ],
    "visit": [
        "houseplant shop bristol", "houseplant shop leeds", "plant shop bristol", "plant shop leeds",
    ],
    "go": [
        "quillfern", "quillfern delivery",
    ],
    "mixed": [
        "easy houseplants for beginners", "low maintenance indoor plants", "monstera", "plant gifts",
        "snake plant",
    ],
}


def rows(source):
    return {r["search"]: r for r in csv.DictReader(StringIO(source("intents.csv")))}


def test_finding_labels_match_the_results_pages(source):
    got = rows(source)
    wrong = [s for intent, searches in LABELS.items() for s in searches if got.get(s, {}).get("intent") != intent]
    assert not wrong, f"look at these results pages again: {wrong}"
    assert len(got) == 40, "keep the 40 searches you were given"


def test_mixed_searches_are_explained(source):
    got = rows(source)
    short = [s for s in LABELS["mixed"] if len(got.get(s, {}).get("note", "").split()) < 6]
    assert not short, f"for each mixed search, say what the results split between (six words or more): {short}"


def test_notes(written):
    parts = written("INTENT_NOTES.md", SECTIONS)
    assert "monstera" in parts["The mixed searches"].lower()

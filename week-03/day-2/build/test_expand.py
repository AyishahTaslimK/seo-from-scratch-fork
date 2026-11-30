from collections import Counter

from seolab import load_csv

COLUMNS = {"search_console": "query", "suggestions": "suggestion", "volumes": "keyword", "competitors": "keyword"}


def test_clean(load):
    clean = load("expand.py").clean
    assert clean("  Plant   POTS? ") == "plant pots"
    assert clean("pet-safe plants") == "pet safe plants"
    assert clean("??") == ""


def test_merge(load):
    got = load("expand.py").merge({"b": ["Plant pots", "plant pots "], "a": ["PLANT POTS?", "ferns", "?"]})
    assert got == {"plant pots": ["a", "b"], "ferns": ["a"]}


def test_ranges_stay_ranges(load):
    rows = [{"keyword": "Ferns", "low": "100", "high": "1000"}, {"keyword": "ferns?", "low": "10", "high": "100"}]
    assert load("expand.py").volume_ranges(rows) == {"ferns": (10, 1000)}


def test_order(load):
    assert load("expand.py").by_volume({"b": (10, 100), "a": (10, 100), "c": (100, 1000)}) == ["c", "a", "b"]


def test_finding_205_rows_are_69_keywords_and_search_console_misses_19(load):
    m = load("expand.py")
    sources = {name: [r[column] for r in load_csv(f"keywords/{name}.csv")] for name, column in COLUMNS.items()}
    merged = m.merge(sources)
    texts = [t for source in sources.values() for t in source]
    assert (len(texts), len(set(texts)), len(merged)) == (205, 163, 69), \
        "205 rows look like 163 different keywords, until you clean them: there are 69"
    assert Counter(len(s) for s in merged.values()) == {3: 28, 4: 21, 2: 17, 1: 3}
    missing = [k for k, s in merged.items() if "search_console" not in s]
    assert len(missing) == 19 and "self watering plant pots" in missing, \
        "Search Console can only list searches that you already appear for"
    assert m.volume_ranges(load_csv("keywords/volumes.csv"))["plant pots"] == (1000, 10000)

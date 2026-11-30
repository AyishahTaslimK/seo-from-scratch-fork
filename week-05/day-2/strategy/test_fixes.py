import csv
from io import StringIO

SECTIONS = {"A polite page that lies": 60, "Not every 404 is a fault": 50, "Who does the work": 40}
SEEN = {
    "/catalogue": "gone", "/plants/boston-fern": "gone", "/plants/no-such-plant": "gone",
    "/plants/calathea": "server error", "/guides/ask": "server error",
    "/plants/orchid": "soft 404", "/plants/string-of-pearls": "soft 404",
    "/plants/venus": "redirect to home", "/spring-sale": "chain", "/sale": "chain",
    "/offers": "redirect", "/guides/watering-tips": "redirect",
    "/winter-sale": "loop", "/winter-offers": "loop",
    "/guides/watering": "ok", "/plants/monstera": "ok", "/plants/page-2": "ok", "/plants/gift-bundle": "ok",
    "/journal/christmas-2023": "ok", "/pots": "ok",
}
FIXES = {"server error": {"fix server"}, "soft 404": {"return 404"}, "redirect to home": {"return 404"},
         "chain": {"redirect"}, "loop": {"redirect", "return 404"}, "redirect": {"none"}, "ok": {"none"}}


def rows(source):
    got = {r["url"]: r for r in csv.DictReader(StringIO(source("fixes.csv")))}
    assert set(got) == set(SEEN), "keep the same 20 URLs"
    return got


def test_what_you_saw(source):
    wrong = [u for u, r in rows(source).items() if r["seen"] != SEEN[u]]
    assert not wrong, f"follow these again: {wrong}"


def test_finding_each_kind_of_problem_has_its_own_fix(source):
    got = rows(source)
    wrong = [u for u, seen in SEEN.items() if seen in FIXES and got[u]["fix"] not in FIXES[seen]]
    assert not wrong, f"does this fix match what you saw? {wrong}"
    assert got["/plants/no-such-plant"]["fix"] == "none", "nothing links to it, so a 404 is correct"
    assert got["/catalogue"]["fix"] == got["/plants/boston-fern"]["fix"] == "remove links", \
        "they have gone, as they should have, but pages still link to them"


def test_targets_and_reasons(source):
    for url, row in rows(source).items():
        assert bool(row["target"]) == (row["fix"] == "redirect"), f"{url}: only 'redirect' has a target"
        assert row["target"] in ("", "/plants"), f"{url}: which page really replaces it?"
        assert len(row["why"].split()) >= 6, f"{url}: say why"


def test_notes(written):
    written("STATUS_NOTES.md", SECTIONS)

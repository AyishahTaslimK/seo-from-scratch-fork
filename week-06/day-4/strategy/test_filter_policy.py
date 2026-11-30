from seolab import load_csv, read_table

SECTIONS = {"The decisions": 0, "Keep the rest out": 80, "If a filter URL is ever indexed": 60,
            "Pages 2 and 3": 50}


def rows(written):
    return {r.get("Filters"): r for r in read_table(written("FILTER_POLICY.md", SECTIONS)["The decisions"])}


def test_finding_people_search_for_pages_that_would_be_empty(written):
    got, plants = rows(written), load_csv("week6/plants.csv")
    searches = [r["filters"] for r in load_csv("week6/filter_searches.csv")]
    assert set(got) == set(searches), "one row for each of the eight recorded searches"
    for text in searches:
        chosen = [part.split("=") for part in text.split("&")]
        count = sum(all(v in p[k].split() for k, v in chosen) for p in plants)
        row = got[text]
        assert row["Plants"] == str(count), f"count the plants for {text} again"
        assert row["Decision"] in ("existing page", "new page", "filter only"), text
        assert count >= 3 or row["Decision"] == "filter only", f"{text} has too few plants for a page"
        assert len(row["Reason"].split()) >= 6, text
    assert got["light=low"]["Decision"] == "existing page", "look for a page that already does this"
    assert sum(r["Decision"] == "existing page" for r in got.values()) == 1


def test_crawling(written):
    text = written("FILTER_POLICY.md", SECTIONS)["Keep the rest out"].lower()
    assert "robots.txt" in text or "fragment" in text, "use one of Google's two ways to prevent crawling"
    assert "canonical" in text


def test_rules(written):
    parts = written("FILTER_POLICY.md", SECTIONS)
    text = parts["If a filter URL is ever indexed"].lower()
    assert "404" in text and "order" in text and "&" in text
    assert "own" in parts["Pages 2 and 3"].lower() and "canonical" in parts["Pages 2 and 3"].lower()

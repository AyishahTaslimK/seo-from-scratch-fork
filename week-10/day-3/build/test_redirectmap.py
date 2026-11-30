from seolab import load_csv


def old(path, title="Blue pot", **known):
    return {"path": path, "title": title, "in_sitemap": "no", "log_hits": "1", "linking_sites": "0", "clicks": "", **known}


def rule(old_path, new="", status=301):
    return {"old": old_path, "new": new, "status": str(status)}


NEW = [{"path": "/", "title": "Blue shop"}, {"path": "/new", "title": "Blue pots"}, {"path": "/same", "title": "Same"},
       {"path": "/help", "title": "Get help"}]


def test_needed_uses_all_four_sources(load):
    rows = [old("/d", log_hits="0", clicks="2"), old("/c", log_hits="0", linking_sites="1"), old("/b"),
            old("/a", log_hits="0", in_sitemap="yes"), old("/z", log_hits="0", clicks="0")]
    assert load("redirectmap.py").needed(rows) == ["/d", "/c", "/b", "/a"]


def test_rules_and_gaps(load):
    check = load("redirectmap.py").check
    rows = [old("/gap"), old("/same"), old("/gone"), old("/good"), old("/unused", log_hits="0")]
    rules = [rule("/gone", status=410), rule("/good", "/new", 308)]
    assert check(rows, rules, NEW) == {"/gap": "no rule"}


def test_each_path_is_followed_to_its_end(load):
    check = load("redirectmap.py").check
    rows = [old(p) for p in ("/lost", "/self", "/x", "/y", "/into", "/one", "/removed")]
    rules = [rule("/lost", "/nowhere"), rule("/self", "/self"), rule("/x", "/y"), rule("/y", "/x"), rule("/into", "/x"),
             rule("/one", "/two", 302), rule("/two", "/new"), rule("/removed", "/ended"), rule("/ended", status=410)]
    assert check(rows, rules, NEW) == {"/lost": "target is missing", "/self": "loop", "/x": "loop", "/y": "loop",
                                       "/into": "loop", "/one": "chain", "/removed": "target is missing"}


def test_status_and_match(load):
    check = load("redirectmap.py").check
    rows = [old("/t"), old("/home"), old("/other"), old("/fine")]
    rules = [rule("/t", "/help", 302), rule("/home", "/"), rule("/other", "/help"), rule("/fine", "/new")]
    assert check(rows, rules, NEW) == {"/t": "temporary", "/home": "check the match", "/other": "check the match"}, \
        "the home page also says 'blue', but it is not a blue pot"


def test_finding_the_check_misses_the_redirect_that_matters_most(load):
    m = load("redirectmap.py")
    rows, rules, pages = (load_csv(f"week10/{name}.csv") for name in ("old_urls", "redirects", "new_pages"))
    assert len(m.needed(rows)) == 26 and sum(r["in_sitemap"] == "yes" for r in rows) == 19, \
        "the old sitemap misses seven paths that people or links still use"
    found = m.check(rows, rules, pages)
    assert len(found) == 10
    assert [p for p, problem in found.items() if problem == "check the match"] == ["/guides/low-light-plants", "/trade"], \
        "one is wrong, and one is right but uses different words"
    assert "/guides/pets" not in found and "/plants/easy" not in found, \
        "both lead to the wrong page. They pass because the titles share the word 'houseplants'"

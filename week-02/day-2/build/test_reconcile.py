from seolab import load_csv


def test_window_includes_both_ends(load):
    daily = [{"date": d} for d in ("2026-10-30", "2026-10-31", "2026-11-01", "2026-11-02")]
    got = load("reconcile.py").in_window(daily, "2026-10-31", days=2)
    assert [r["date"] for r in got] == ["2026-10-31", "2026-11-01"]


def test_reconcile_by_hand(load):
    got = load("reconcile.py").reconcile(
        [{"clicks": "6", "impressions": "60"}, {"clicks": "4", "impressions": "40"}],
        [{"clicks": "7", "impressions": "70"}],
        [{"clicks": "5", "impressions": "90"}, {"clicks": "5", "impressions": "30"}])
    assert got == {"clicks": 10, "query_clicks": 7, "unlisted_clicks": 3, "unlisted_share": 0.3,
                   "page_clicks": 10, "impressions": 100, "page_impressions": 120, "extra_page_impressions": 20}


def test_no_clicks(load):
    assert load("reconcile.py").reconcile([], [], [])["unlisted_share"] == 0.0


def test_finding_the_tables_disagree_in_both_directions(load):
    m = load("reconcile.py")
    got = m.reconcile(m.in_window(load_csv("gsc/daily.csv"), "2026-10-26"),
                      [r for r in load_csv("gsc/queries.csv") if r["period"] == "after"],
                      [r for r in load_csv("gsc/pages.csv") if r["period"] == "after"])
    assert (got["clicks"], got["query_clicks"], got["unlisted_clicks"]) == (5877, 4809, 1068)
    assert round(got["unlisted_share"], 3) == 0.182, "18% of clicks have no search listed"
    assert got["page_clicks"] == got["clicks"], "each click lands on one page"
    assert got["extra_page_impressions"] == 7616, "pages count impressions that the property counts once"

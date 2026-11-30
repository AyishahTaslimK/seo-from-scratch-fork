from seolab import load_csv


def row(site, podmarsh, stemwright, quillfern=0, relevant="yes"):
    return {"site": site, "topic": "t", "relevant": relevant, "podmarsh": str(podmarsh),
            "stemwright": str(stemwright), "quillfern": str(quillfern)}


def test_prospects(load):
    got = load("linkgap.py").prospects([row("b", 10, 2), row("ours", 5, 5, 1), row("none", 0, 0), row("a", 0, 1, 0, "no")])
    assert got == [{"site": "b", "topic": "t", "relevant": True, "rivals": 2, "links": 12},
                   {"site": "a", "topic": "t", "relevant": False, "rivals": 1, "links": 1}]


def test_other_names(load):
    rows = [{"site": "s", "topic": "t", "relevant": "yes", "us": "0", "x": "3"}]
    assert load("linkgap.py").prospects(rows, ours="us", rivals=("x",))[0]["links"] == 3


def test_two_orders(load):
    m = load("linkgap.py")
    found = m.prospects([row("c", 9, 0), row("b", 1, 1), row("a", 9, 0), row("d", 99, 99, 0, "no")])
    before = list(found)
    assert [p["site"] for p in m.by_links(found)] == ["d", "a", "c", "b"]
    assert [p["site"] for p in m.by_fit(found)] == ["b", "a", "c"]
    assert found == before, "do not change the list you were given"


def test_finding_the_two_orders_share_none_of_their_top_three_choices(load):
    m = load("linkgap.py")
    found = m.prospects(load_csv("week9/gap.csv"))
    links, fit = [p["site"] for p in m.by_links(found)], [p["site"] for p in m.by_fit(found)]
    assert len(found) == 9 and len(fit) == 6
    assert links[:3] == ["linkhub.example", "couponpile.example", "ownersblog.example"]
    assert fit[:3] == ["plantdoctors.example", "rentersathome.example", "botanicclub.example"]
    assert "ownersblog.example" in fit, "Podmarsh owns this blog. Only its topic shows that, so read the topics"

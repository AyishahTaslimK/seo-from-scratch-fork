from pathlib import Path

from seolab.bench import Bench
from seolab.fakeweb import FakeWeb

PARTS = ("fetchlog.py", "statuses.py", "directives.py", "canonicals.py", "onpage.py", "richdata.py")


def test_kit_runs_on_a_site_that_it_has_not_seen(load, tmp_path):
    for name in PARTS:
        load(name)
    m = load("kit.py")
    root = tmp_path / "new-site.example"
    (root / "toys").mkdir(parents=True)
    text = "<h1>{0}</h1><p>This invented page has enough words for the bench to keep it, and it is about {0}.</p>"
    links = "".join(f'<a href="/toys/{n}">{n}</a>' for n in range(5))
    (root / "index.html").write_text("<title>Toys</title>" + text.format("toys") + links)
    for n in range(5):
        (root / "toys" / f"{n}.html").write_text(f"<title>Toy {n}</title>" + text.format(f"toy {n}")
                                                 + '<a href="/help-old">help</a>')
    (root / "help.html").write_text("<title>Help</title>" + text.format("help"))
    (root / "_server.json").write_text('{"redirects": {"/help-old": [301, "/help-page"], "/help-page": [301, "/help"]}}')
    found = m.symptoms(Bench(FakeWeb(tmp_path)), "new-site.example")
    assert len(found) == 5, "each of the five pages has a link to the chain"
    assert [(c["cause"], c["change"], len(c["urls"])) for c in m.causes(found)] == [
        ("redirect chain", "https://new-site.example/help-page", 5)], "five symptoms have one cause"


def test_kit_is_the_one_you_tested_on_thursday(source):
    day4 = Path(__file__).parents[2] / "day-4" / "build"
    for name in (*PARTS, "kit.py"):
        assert "def " in source(name), f"copy {name} here"
        assert source(name) == (day4 / name).read_text(), f"{name} is different from your day 4 copy"

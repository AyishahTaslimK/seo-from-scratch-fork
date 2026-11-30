import csv

from seolab import site_facts


def make(tmp_path):
    root = tmp_path / "web" / "a.example"
    root.mkdir(parents=True)
    (root / "index.html").write_text('<title>Home</title><a href="/old">x</a><a href="/hidden">y</a><a href="/">home</a>')
    (root / "new.html").write_text('<title>New</title><link rel="canonical" href="/"><meta name="robots" content="noindex">')
    (root / "robots.txt").write_text("User-agent: *\nDisallow: /hidden\nSitemap: https://a.example/sitemap.xml\n")
    (root / "sitemap.xml").write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      "<url><loc>https://a.example/new</loc></url></urlset>")
    (root / "_server.json").write_text('{"redirects": {"/old": [301, "/new"]}}')
    return str(tmp_path / "web")


def test_facts_are_facts(tmp_path, capsys):
    folder, out = make(tmp_path), tmp_path / "facts.csv"
    assert site_facts.main(["a.example", "--folder", folder, "--save", str(out)]) == 0
    rows = {r["url"]: r for r in csv.DictReader(out.open())}
    assert rows["https://a.example/hidden"]["status"] == "blocked"
    assert rows["https://a.example/old"]["goes_to"] == "https://a.example/new"
    new = rows["https://a.example/new"]
    assert (new["noindex"], new["canonical"], new["in_sitemap"], new["pages_linking"]) == ("meta", "https://a.example/", "yes", "0")
    assert rows["https://a.example/"]["pages_linking"] == "0", "a page's link to itself does not count"


def test_one_url_and_unknown_names(tmp_path, capsys):
    folder = make(tmp_path)
    assert site_facts.main(["a.example", "--folder", folder, "--url", "/old"]) == 0
    assert "https://a.example/\n" in capsys.readouterr().out
    assert site_facts.main(["a.example", "--folder", folder, "--url", "/none"]) == 1
    assert site_facts.main(["b.example", "--folder", folder]) == 1

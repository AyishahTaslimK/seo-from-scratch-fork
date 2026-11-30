from seolab.fakeweb import Response

Q = "https://quillfern.example"


def test_meta_rules(load):
    m = load("directives.py")
    html = ('<meta name="ROBOTS" content="NoIndex, follow"><meta name="googlebot" content="nosnippet">'
            '<meta name="otherbot" content="noarchive">')
    assert m.meta_rules(html) == {"noindex", "follow", "nosnippet"}
    assert m.meta_rules("<meta name='robots' content='none'>") == {"noindex", "nofollow"}


class TestHeaderRules:
    def test_rules_for_everyone(self, load):
        assert load("directives.py").header_rules("NOINDEX, nofollow") == {"noindex", "nofollow"}
        assert load("directives.py").header_rules("") == set()

    def test_rules_for_another_crawler_are_not_ours(self, load):
        m = load("directives.py")
        value = "nofollow, otherbot: noindex, nosnippet, googlebot: max-snippet:20"
        assert m.header_rules(value) == {"nofollow", "max-snippet:20"}
        assert m.header_rules(value, "otherbot") == {"nofollow", "noindex", "nosnippet"}

    def test_max_snippet_is_not_the_name_of_a_crawler(self, load):
        assert load("directives.py").header_rules("max-snippet:50, noindex") == {"max-snippet:50", "noindex"}


def test_page_rules_join_both(load):
    r = Response("u", 200, {"x-robots-tag": "googlebot: nosnippet"}, '<meta name="robots" content="noindex">')
    assert load("directives.py").page_rules(r) == {"noindex", "nosnippet"}


def test_query_strings_count(load):
    class Web:
        def fetch(self, url):
            return Response(url, 200, {}, '<meta name="robots" content="noindex">')

    urls = ["https://t.example/a?sort=x", "https://t.example/a"]
    assert load("directives.py").unreadable_noindex(Web(), "User-agent: *\nDisallow: /*?sort=", urls) == urls[:1]


def test_finding_three_private_pages_have_a_noindex_nobody_can_read(load, bench2):
    m, web = load("directives.py"), bench2.web
    files = web.files("quillfern.example")
    found = m.unreadable_noindex(web, bench2.robots("quillfern.example"), files)
    assert [u.replace(Q, "") for u in found] == ["/staging/home", "/trade", "/wholesale"]
    readable = [u.replace(Q, "") for u in files if "noindex" in m.page_rules(web.fetch(u)) and u not in found]
    assert readable == ["/guides/care-sheet", "/plants/monstera-xl", "/plants/peace-lily", "/plants/zz-plant"]

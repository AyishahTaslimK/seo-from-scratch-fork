from collections import Counter

from seolab import DATA, load_json

AGENT = "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
DNS = {
    "reverse": {"192.0.2.1": "Crawl-192-0-2-1.GOOGLEBOT.com.", "192.0.2.2": "geo-crawl-192-0-2-2.geo.googlebot.com",
                "192.0.2.3": "crawl.googlebot.com", "192.0.2.4": "crawl.googlebot.com.bad.example",
                "192.0.2.5": "crawl.notgooglebot.com", "192.0.2.6": "192-0-2-6.gae.googleusercontent.com"},
    "forward": {"crawl-192-0-2-1.googlebot.com": ["192.0.2.1"], "geo-crawl-192-0-2-2.geo.googlebot.com": ["192.0.2.9", "192.0.2.2"],
                "crawl.googlebot.com.bad.example": ["192.0.2.4"], "crawl.notgooglebot.com": ["192.0.2.5"],
                "192-0-2-6.gae.googleusercontent.com": ["192.0.2.6"]},
}


def test_read_log(load):
    text = ('192.0.2.1 - - [02/Nov/2026:00:53:07 +0000] "GET /a?x=1 HTTP/1.1" 200 902 "-" "Agent one"\n'
            "a broken line\n"
            '2001:db8::1 - - [03/Nov/2026:01:00:00 +0000] "HEAD / HTTP/2" 304 - "https://a.example/" "Agent two"\n')
    assert load("verifybot.py").read_log(text) == [
        {"ip": "192.0.2.1", "when": "02/Nov/2026:00:53:07 +0000", "method": "GET", "path": "/a?x=1", "status": 200,
         "agent": "Agent one"},
        {"ip": "2001:db8::1", "when": "03/Nov/2026:01:00:00 +0000", "method": "HEAD", "path": "/", "status": 304,
         "agent": "Agent two"}]


def test_ranges_hold_both_kinds_of_address(load):
    ranges = {"prefixes": [{"ipv6Prefix": "2001:db8:10::/64"}, {"ipv4Prefix": "192.0.2.0/27"}]}
    inside = load("verifybot.py").in_ranges
    assert [inside(ip, ranges) for ip in ("192.0.2.31", "192.0.2.32", "2001:db8:10::5", "2001:db8:11::5")] == [
        True, False, True, False], "compare addresses as numbers: 192.0.2.32 is just outside the range"


def test_dns_must_lead_back(load):
    check = load("verifybot.py").dns_check
    assert [check(f"192.0.2.{n}", DNS) for n in range(1, 8)] == [
        "confirmed", "confirmed", "does not lead back", "wrong domain", "wrong domain", "wrong domain",
        "no reverse DNS"], "anyone can choose the reverse DNS name of their own address"


def test_verdict(load):
    m = load("verifybot.py")
    ranges = {"prefixes": [{"ipv4Prefix": "203.0.113.0/24"}]}
    assert m.verdict({"ip": "203.0.113.5", "agent": "Firefox"}, ranges, DNS) == "other"
    assert m.verdict({"ip": "203.0.113.5", "agent": "GOOGLEBOT"}, ranges, DNS) == "in the ranges"
    assert m.verdict({"ip": "192.0.2.1", "agent": AGENT}, ranges, DNS) == "confirmed"
    assert m.is_verified({"ip": "192.0.2.1", "agent": AGENT}, ranges, DNS) is True
    assert m.is_verified({"ip": "192.0.2.6", "agent": AGENT}, ranges, DNS) is False


def test_finding_most_of_googlebot_is_not_googlebot(load):
    m = load("verifybot.py")
    rows = m.read_log((DATA / "week10" / "access.log").read_text(encoding="utf-8"))
    ranges, dns = load_json("week10/ranges.json"), load_json("week10/dns.json")
    assert Counter(m.verdict(row, ranges, dns) for row in rows) == {
        "other": 640, "in the ranges": 560, "confirmed": 80, "wrong domain": 240, "does not lead back": 110,
        "no reverse DNS": 770}
    assert sum(m.is_verified(row, ranges, dns) for row in rows) == 640, "of the 1,760 that use the name"

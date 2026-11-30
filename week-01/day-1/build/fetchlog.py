# Day 1 - follow a URL through its redirects, by hand.
#
#   follow(web, url, max_hops=10) -> dict
#       web is a seolab FakeWeb. web.fetch(url) returns .status, .headers (lower-case
#       names) and .text, and never follows a redirect for you.
#       A redirect is a status from 300 to 399 with a "location" header. The location
#       may be relative ("/plants"), so join it to the current URL (urllib.parse.urljoin).
#       Returns {"hops": [(url, status), ...], "final": url or None, "problem": ...}
#         hops      every URL fetched, in order, the first one included
#         final     the URL that did not redirect; None if there is a problem
#         problem   None, "loop" (the next URL was already fetched; do not fetch it again)
#                   or "too many" (more than max_hops redirects)
#       With max_hops=10, ten redirects and then a page is fine; an eleventh redirect is
#       "too many", and hops then holds the 11 URLs fetched.
#
#   label(result) -> str
#       result comes from follow(). The problem, if there is one; "error" if the last
#       status is not 200; "redirect" if it reached a 200 after one or more redirects;
#       otherwise "ok".
#
# Why: a browser hides all of this. It shows you the last page and not the three hops
# it took, or the loop a crawler gave up on.

# Day 4 - which links lead to a page that no longer works?
#
# Copy your day 1 backlinks.py into this folder, and import what you need.
# week9/targets.csv has path, status, location (where a redirect goes now) and
# replacement (the page that the owner says replaced it), all as text. Either of the
# last two can be "".
#
#   action(target) -> str
#       Return the first that fits:
#         "fix the server"     status is 429, or 500 or more
#         "fix the redirect"   status is 301, 302, 307 or 308, there is a replacement,
#                              and location is a different page
#         "add a redirect"     status is 404 or 410, and there is a replacement
#         "ask a person"       status is 404 or 410, and there is no replacement
#         "working"            otherwise
#
#   opportunities(links, targets) -> list[dict]
#       Use unique links with the status "live", whose path is in targets and whose
#       action is not "working". Ignore any query string. Return one dict for each path:
#         {"path", "action", "sites": how many sites link to it,
#          "followed_sites": how many sites have a followed link to it}
#       Most sites first, with ties in path order.
#
# Why count sites: 20 broken links from one site may need only one email. And why ask a
# person: if nothing replaces the page, a redirect would mislead people. Perhaps the
# page should come back.

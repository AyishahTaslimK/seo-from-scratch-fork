# Day 2 - what really happens when a crawler asks for a URL?
#
# Copy your week 1 fetchlog.py into this folder, and import follow from it.
#
# MISSING is a list of phrases that mean "there is nothing here". Use exactly these:
#     "page not found", "can't find that page", "no longer available",
#     "no longer exists"
#
#   looks_missing(html) -> bool
#       True if the page's text (all of it, including the title) contains any of the
#       phrases, ignoring case. Treat a curly apostrophe (’) as a straight one (').
#
#   classify(web, url) -> str
#       Follow the URL, then return the first of these that fits:
#         "loop" or "too many"   the problem that follow() found
#         "gone"                 the last status is 404 or 410
#         "server error"         it is 429, or 500 or more
#         "other error"          it is anything else but 200
#         "soft 404"             the last page looks missing
#         "redirect to home"     there was a redirect, and it ended at the home page
#         "chain"                there were two or more redirects
#         "redirect"             there was one
#         "ok"
#
# Why 429 is a server error: Google says it treats 429 as a sign that the server has
# too much to do. Why a redirect to the home page has its own label: the visitor asked
# for something that has gone, and got an unrelated page. Google treats it as a soft 404.

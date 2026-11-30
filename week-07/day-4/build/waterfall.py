# Day 4 - split LCP into four parts, and find the first one to fix.
#
# seolab.load_json("week7/lab.json") is a list of invented lab runs. Each has "template",
# "run" ("fast" or "phone"), "element" ("img" or "text") and times in milliseconds from
# the start of the visit:
#     ttfb        the first part of the HTML arrives
#     load_start  the main image starts to load   (None if it is text)
#     load_end    the main image has loaded       (None if it is text)
#     lcp         the largest thing on the screen appears
#
# SHARES is a dict of web.dev's rough guide to a healthy LCP, in this order:
#     "ttfb" 0.4, "load delay" 0.1, "load time" 0.4, "render delay" 0.1
#
#   split(run) -> dict
#       The four parts, in milliseconds, with SHARES' names. They add up to lcp.
#       For text, the two middle parts are 0, and everything after ttfb is render delay.
#
#   first_fix(run, good=2500) -> str or None
#       None if lcp is good or less: web.dev says that the shares then matter little.
#       Otherwise, the part that is furthest above its share of lcp, in milliseconds.
#       For a tie, the one that comes first in SHARES.
#
#   compare(lab_lcp, field_p75, good=2500) -> str
#       "both good", "both slow", "only the lab is good" or "only the field is good"
#
# Why the shares: web.dev calls them guidelines, not strict rules. Delay parts should be
# close to zero, so a long delay often points to the first fix.

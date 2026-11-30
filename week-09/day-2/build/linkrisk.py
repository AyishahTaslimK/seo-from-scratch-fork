# Day 2 - find link patterns for a person to look at, then count the mistakes.
#
# Copy your day 1 backlinks.py into this folder, and import what you need.
#
#   flags(rows, sales_words=("buy", "cheap", "best"), many_links=50, same_day=5) -> dict
#       Use only unique, followed links. For each site, look for:
#         "sales words"         a link's anchor has one of the sales words as a whole
#                               word, ignoring case
#         "many links"          the site has at least many_links of them
#         "same day and words"  at least same_day different sites, including this one,
#                               have a link with the same first_seen and the same anchor
#                               (ignore its case and any spaces at the ends)
#       Returns {site: its reasons, sorted}, in site order. Leave out any site without
#       a reason.
#
#   review(flagged, judged) -> dict
#       judged is {site: "fine" or "problem"}, as a person decided. Returns three lists
#       of sites from judged, each in alphabetical order:
#         "right"        flagged, and a problem
#         "false_alarm"  flagged, and fine
#         "missed"       not flagged, and a problem
#
# Why a person decides: a pattern does not show who paid or why. These limits are the
# course's. They are not Google's.

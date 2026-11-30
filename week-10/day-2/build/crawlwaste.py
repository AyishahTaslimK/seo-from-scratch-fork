# Day 2 - what does Googlebot ask for, and does this site need to care?
#
# Copy your day 1 verifybot.py into this folder. The last test uses it.
#
#   url_class(row) -> str
#       row is one row from read_log. Use the first one that fits:
#         "page"         status 304: the page has not changed since the last visit
#         "redirect"     any other status from 300 to 399
#         "error"        status 400 or more
#         "crawl file"   the path, without any query string, is /robots.txt or /sitemap.xml
#         "parameters"   the URL has a query string
#         "page"         anything else
#
#   shares(rows) -> dict
#       {class: its percentage of the rows, rounded to a whole number}, only for the
#       classes that appear. rows always has at least one row.
#
#   reasons_to_act(site, share=0.25) -> list
#       site is a row of crawl_sites.csv, so every value is text. Return [] if
#       crawled_same_day is "yes". Otherwise, return the reasons that fit, in this order:
#         "very large, and changes every week"   1,000,000 pages or more, and "changes"
#                                                is weekly or daily
#         "large, and changes every day"         10,000 pages or more, and "changes" is
#                                                daily. Only if the first does not fit
#         "many URLs are discovered but not indexed"
#                                                discovered_not_indexed divided by pages
#                                                is at least share. If there are no
#                                                pages, it does not fit
#
# Google calls its sizes rough estimates, and gives no number for "a large portion". The
# 0.25 is the course's. A reason means "look into it". It does not prove a problem.

# Day 3 - turn the bench's evidence about a page into one stage and one reason.
#
#   diagnose(page, position, impressions=0, clicks=0) -> (stage, reason)
#       page is what bench.page(url) returns. position is the page's place in the top
#       10, or None. Check in this order, and return at the first that is true:
#
#         found_by is empty              ("crawl", "not found")
#         blocked                        ("crawl", "blocked by robots.txt")
#         location is set, hops is -1    ("crawl", "redirect loop")
#         location is set                ("crawl", "redirect")
#         status is not 200              ("crawl", "status 404")  with the real number
#         noindex is set                 ("index", "noindex (meta)")  or "noindex (header)"
#         duplicate_of is set            ("index", "duplicate")
#         not indexed                    ("index", "too little text")
#         position is None               ("rank", "not in the top 10")
#         at least 100 impressions, and clicks / impressions below 0.01
#                                        ("click", "shown but rarely clicked")
#         otherwise                      ("none", "working")
#
#   count_stages(bench, urls) -> dict
#       {"crawl": n, "index": n, "indexed": n}: how many of the URLs were lost at each
#       of the first two stages, and how many reached the index.
#
# Why the order matters: a page can have several faults, but only the first one is
# stopping it today. Fix a title on a blocked page and nothing changes.

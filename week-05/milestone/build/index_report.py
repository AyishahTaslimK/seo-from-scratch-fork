# Week 5 milestone - one state and one reason for every URL on a site.
#
# Copy fetchlog.py (week 1), directives.py, statuses.py, canonicals.py and sitemaps.py
# into this folder, and import what you need from them.
#
# ORDER is the list of states, in this order:
#     not found, blocked, failing, redirect, noindex, canonical, thin, check, ready
#
#   state(web, robots_text, page) -> (state, reason)
#       page is what bench.page(url) returns. Return the first that fits:
#         found_by is empty       ("not found", "no link and not in the sitemap")
#         blocked                 ("blocked", its robots_rule). If its noindex cannot be
#                                 read, add ", and its noindex cannot be read"
#         classify() gives loop, too many, gone, server error, other error or soft 404
#                                 ("failing", that label)
#         it gives redirect to home, chain or redirect
#                                 ("redirect", that label)
#         its page rules include noindex
#                                 ("noindex", "crawlers can read it")
#         it declares another URL as its canonical
#                                 ("canonical", what problem() returns, or "names the
#                                 page it copies" if that is None)
#         duplicate_of is set     ("canonical", "same text as {that URL}")
#         it is not indexed       ("thin", "too little text")
#         problem() finds something
#                                 ("check", what it found)
#         otherwise               ("ready", "can be indexed")
#
#   build(bench, site) -> list[dict]
#       For every URL on https://{site}/ that is in bench.records, or in
#       bench.web.files(site), return {"url", "state", "reason"}. Sort by state, in
#       ORDER, then by URL.
#
#   report(rows, entries, changes) -> str
#       entries come from read_sitemap, and changes from compare. The text ends with one
#       newline. Each of the two summaries is one line:
#           # Indexing report
#
#           77 URLs: 2 not found, 6 blocked, 8 failing, ... 39 ready.
#
#           Sitemap: 32 entries, 9 that should not be there, 19 missing. Dates: all the same.
#
#           | URL | State | Reason |
#           |---|---|---|
#           | https://... | not found | no link and not in the sitemap |
#       The first summary gives all nine states in ORDER, even those with 0. The table
#       leaves out the "ready" URLs.
#
#   main(argv=None) -> int
#       python3 index_report.py [FOLDER ...]
#       Use Bench(web2(*folders)) and quillfern.example. For compare, use only that
#       site's URLs from bench.records. Print the report, and return 0. Run it only
#       under if __name__ == "__main__".
#
# Why one state for each URL: a page can have three faults, but only the first one is
# stopping it today. A list of every fault does not say where to start.

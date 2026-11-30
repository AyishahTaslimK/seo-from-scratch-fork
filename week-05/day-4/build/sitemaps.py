# Day 4 - compare a sitemap with the pages that can be indexed.
#
#   read_sitemap(xml) -> list[tuple]
#       (loc, lastmod) for each <url>, in order, without spaces at either end. lastmod is
#       None if it is missing. Use xml.etree.ElementTree and the sitemap namespace:
#       http://www.sitemaps.org/schemas/sitemap/0.9
#       Only use this on a sitemap you trust.
#
#   reason(page) -> str or None
#       page is what bench.page(url) returns. Why should this URL not be in a sitemap?
#       Return the first that fits:
#         "blocked"          blocked is True
#         "redirect"         location is set
#         "error"            status is not 200
#         "noindex"          noindex is set
#         "duplicate"        duplicate_of is set
#         "too little text"  indexed is False
#         None               it can be indexed
#
#   compare(entries, pages) -> dict
#       entries come from read_sitemap, and pages is {url: bench page}. Returns
#         {"remove": [(url, reason), ...],   listed, but should not be. If the URL is
#                                            not in pages, its reason is "not found"
#          "add": [url, ...]}                indexed, but not listed
#       Both in URL order, with each URL once.
#
#   lastmod_pattern(entries) -> str
#       "none" if there are no dates. "all the same" if there are two or more dates and
#       they are all the same. Otherwise, "varied".
#
# Why lastmod matters: Google uses it only if it is consistently accurate. If every
# date is the day the file was built, they say nothing about the pages.

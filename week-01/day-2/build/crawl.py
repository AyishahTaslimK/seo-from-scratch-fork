# Day 2 - a crawler that finds a site's pages the way a search engine starts to: by
# following links.
#
# Write it yourself: do not import from seolab.bench. Use seolab.robots for robots.txt.
#
#   links(html, base_url) -> list[str]
#       The href of every <a> that has one, as a full URL, with any "#fragment" removed.
#       In page order, each URL once. A <span onclick="..."> is not a link.
#
#   crawl(web, start, limit=500) -> dict
#       Breadth-first from start, on start's site only. Returns, in the order visited,
#           {url: {"depth": int, "status": int or None}}
#       - Fetch the site's robots.txt first. A status other than 200 means no rules.
#       - For each URL, ask allowed(rules, "Googlebot", path), where path includes
#         "?" and the query string if there is one. If it is not allowed, do not fetch
#         it: record status None.
#       - A 200 page adds its links, one level deeper. A redirect adds its target, one
#         level deeper. Any other status adds nothing.
#       - "/plants" and "/plants?sort=price" are different URLs.
#       - Ignore the sitemap today. Stop once limit URLs are recorded.
#
# Why breadth-first: depth is then the fewest clicks from the start page, which is the
# number week 6 needs. Depth-first finds the same pages and gets the depths wrong.

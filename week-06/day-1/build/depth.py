# Day 1 - how many clicks is each page from the home page?
#
# seolab.graph.site_graph(bench, site) returns (pages, links). Each link is
# (from, to, text). Your functions must ignore anything after the first two items.
#
#   depths(links, start) -> dict
#       {url: the fewest clicks from start}, with start at 0. Breadth-first. Leave out
#       pages that cannot be reached.
#
#   orphans(pages, links, start) -> list[str]
#       The pages, sorted, that no OTHER page links to. The start page never counts as
#       an orphan.
#
#   unreachable(pages, links, start) -> list[str]
#       The pages, sorted, that no chain of clicks from start can reach.
#
#   deep_pages(pages, links, start, limit=2) -> list[tuple]
#       (page, clicks) for pages more than limit clicks away. Deepest first, with ties
#       in URL order. Leave out unreachable pages, because they have no depth.
#
# Why orphans and unreachable pages differ: two pages that link only to each other are
# not orphans, but nobody can reach them by clicking from the home page.

# Day 2 - internal PageRank: first the formula as the 1998 paper prints it, then one
# whose total is 1.
#
# First, work out one round on paper. A links to B and C, B links to C, C links to A,
# and D links to C. The bench has its own version. Write yours without copying it.
#
#   outgoing(pages, links) -> dict
#       {page: set of pages it links to}, with every page as a key. Use only links
#       between two different pages that are both in pages. Links may have more than
#       two parts, so use only the first two. Repeated links count once.
#
#   as_printed(pages, links, damping=0.85, rounds=100) -> dict
#       Every page starts at 1.0. In each round, every page's new rank is
#           (1 - damping) + damping x (the sum of rank / number of outgoing links, for
#                                      each page that links to it)
#       Use the previous round's ranks throughout. Do nothing special for a page with no
#       outgoing links.
#
#   pagerank(pages, links, damping=0.85, rounds=100) -> dict
#       Every page starts at 1 / number of pages. It is the same, with two changes:
#         - use (1 - damping) / number of pages
#         - "stuck" pages have no outgoing links. Add up their ranks from the previous
#           round. Give every page damping x that total / number of pages
#       The ranks add up to 1. There will always be at least one page.
#
#   top(ranks, n=10) -> list[tuple]
#       (page, rank) pairs, highest first, with ties in page order.
#
# Why two versions: the paper says that its ranks add up to 1. Check whether they do.

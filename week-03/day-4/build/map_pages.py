# Day 4 - which Quillfern page answers each group of searches?
#
# seolab.load_csv("keywords/query_pages.csv") has rows with:
#     query, page, clicks, impressions, position     (as text)
#
#   group_pages(groups, rows) -> dict
#       groups is {search: head}, from cluster(). Returns
#           {head: {page: its total impressions for searches in that group}}
#       Skip rows whose query is not in groups.
#
#   competing(pages_by_group, share=0.15) -> dict
#       {head: [pages]} for groups where two or more pages EACH have at least this share
#       of the group's impressions. Most impressions first; ties in alphabetical order.
#
#   gaps(groups, pages_by_group) -> list[str]
#       The heads for which no page was shown, in alphabetical order.
#
# Why "gaps" does not mean "write a page": this data shows only the pages that search
# engines have shown. The right page may exist and be lost at the crawl stage.

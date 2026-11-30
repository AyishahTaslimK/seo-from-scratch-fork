# Day 1 - find pages whose title, heading or description lets them down.
#
#   read(html) -> dict
#       {"title": str, "h1": [every h1's text], "description": str}
#       Use Beautiful Soup. Missing text is "". Strip spaces from both ends.
#
#   check(pages, brand="Quillfern") -> dict
#       pages is {url: html}. Returns {url: [problems]}, only for URLs with a problem.
#       Problems, in this order:
#         "no title"                         the title is empty
#         "duplicate title"                  another page has the same title, ignoring
#                                            case (do not use this for empty titles)
#         "title and h1 share no words"      there is a title and at least one h1. Compare
#                                            the first h1 with the title, using
#                                            seolab.bench.words, without the brand's words
#         "0 h1 headings" or "2 h1 headings" if there is not exactly one (give the number)
#         "no description"                   the description is empty
#         "duplicate description"            another page has the same one, ignoring case
#
# These are prompts to look at a page, not Google's rules. Google sets no maximum length
# for a title or description, and it does not require exactly one h1.

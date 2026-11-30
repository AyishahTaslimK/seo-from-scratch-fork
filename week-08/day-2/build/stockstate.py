# Day 2 - do the page, its markup and its status agree with the stock?
#
#   availability(value) -> str or None
#       The last part of the value: "https://schema.org/InStock" and "InStock" both give
#       "InStock". None if the value is None or "".
#
#   problems(item, response) -> list[str]
#       item has "state" and "replacement". response has "status", "location", "text"
#       and "availability" (from the markup, or None). "Says it is out of stock" means
#       that the text contains "out of stock", ignoring case.
#
#       state "replaced"   ["should redirect for good to its replacement"] unless the
#                          status is 301 or 308. If it is, ["redirects to the wrong page"]
#                          when location is not the replacement
#       state "gone"       ["should return 404 or 410"] if it returns anything else
#       state "in_stock" or "back_soon"
#                          ["should return 200"] if it does not, and stop there.
#                          Otherwise, both of these that fit, in this order:
#           in_stock    "page says it is out of stock"
#                       "markup says OutOfStock"    (the value, if it is not InStock)
#           back_soon   "page does not say it is out of stock"
#                       "markup says InStock"       (the value, if it is not OutOfStock)
#                          No availability in the markup is not a problem here.
#       Return [] if nothing is wrong.
#
#   group_problems(group) -> list[str]     a ProductGroup, such as one pot in two sizes
#       All that fit, in this order:
#         "group: no name", "group: no productGroupID"
#         "group: fewer than two variants"    from its "hasVariant" list
#         "variant: no sku", then "variant: repeated sku"
#         "variant: no url", then "variant: repeated url"
#       Give each one only once. Empty values do not count as repeats. This checks the
#       course's rules, not everything that Google's guide asks for.
#
# Why: people, markup and the status code all say whether a plant is for sale. If they
# disagree, at least one of them is wrong.

# Day 1 - is the markup complete, and does it match the page?
#
# BUSINESS is the set of types: LocalBusiness, Organization, Store, GardenStore
# RETIRED is the set of types whose rich result has been retired: FAQPage
#
#   as_list(value) -> list
#       A list stays the same, None becomes [], and anything else becomes a list of one.
#
#   nodes(html) -> (list, int)
#       (every JSON-LD object, the number of scripts with invalid JSON). A script can
#       hold one object or a list. Replace an object that has "@graph" with the objects
#       in its list. Carry on after invalid JSON. Ignore anything that is not an object,
#       such as plain text: one strange script must not stop the whole check.
#
#   product_problems(node) -> list[str]     what Google needs for a merchant listing
#       "product: no name", "product: no image", and then "product: no offers" (stop
#       there) or, for each offer:
#       "product: no price above zero" (also if its price is not a number, or missing)
#       "product: no priceCurrency"
#       This course always uses offers.price, not priceSpecification.
#
#   breadcrumb_problems(node) -> list[str]
#       "breadcrumb: fewer than two steps"
#       "breadcrumb: positions are not 1, 2, 3"   they must go 1, 2, 3 and so on
#       then for each step: "breadcrumb: step 2 has no name", and
#       "breadcrumb: step 2 has no URL" (from "item"; the last step may leave it out)
#
#   visible_problems(html, node) -> list[str]
#       Look in the text of <main>, or the whole page if there is no <main>:
#       "not on the page: name"     ignore case
#       "not on the page: price"    for each offer with a price above zero. Compare it as
#                                   a number with every amount after a "£"
#       "not on the page: rating"   the aggregateRating's ratingValue, if there is one.
#                                   4.9 must not match 14.9 or 4.95
#
#   check(html) -> list[str]
#       "invalid JSON" once for each bad script. Then for each object, in order:
#         Product           product_problems, then visible_problems
#         BreadcrumbList    breadcrumb_problems
#         a BUSINESS type with an aggregateRating or review:
#                           "own rating: cannot show stars"
#         a RETIRED type    "retired: FAQPage"
#       An "@type" may be a list.
#
# Why check the page too: markup can be valid and complete, and give the wrong price.
# Google says not to mark up anything that people cannot see.

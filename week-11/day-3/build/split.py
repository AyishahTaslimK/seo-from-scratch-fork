# Day 3 - split pages, not people: match them, then let chance choose.
#
# pages come from pages.csv: page, template, clicks (a typical 28 days last winter, before
# the test) and planned_change. Every value is text.
#
#   eligible(pages, minimum=40) -> list
#       Keep pages with at least that many clicks, and a planned_change of "no".
#
#   make_pairs(pages) -> list of (page, page)
#       Sort by template, then most clicks first, then page. Within each template, pair
#       neighbours: the first and second, the third and fourth, and so on. Leave out the
#       last page if a template has an odd number. Keep the pairs in this order.
#
#   assign(pairs, seed) -> list of dicts
#       Choose at random which page of each pair is "test". The other is "control". Use
#       random.Random(seed), so the same seed always gives the same groups. Each row has:
#       page (its path), pair (the first is 1), group and clicks (a number). Every pair
#       needs its own random choice.
#
#   assign_at_random(pages, seed) -> list of dicts
#       For comparison only. Shuffle a COPY of pages with random.Random(seed). The first
#       half are "test" and the second half are "control". Leave out the last page if
#       there is an odd number. Each row has: page, group and clicks (a number).
#
#   imbalance(rows) -> float
#       How far apart the groups' total clicks are, as a percentage of the control
#       group's total. Never negative.
#
#   typical_worst(method, data, runs=1000) -> float
#       Run method(data, seed) with each seed from 0 to runs - 1. Sort the imbalances,
#       and return the one at 95% (number 950 of 1,000), with one decimal place.
#
# Why the plan comes first: never look at results from after the start to choose or
# change a group. Do not try seeds until you like the groups. Write one down, and use it.

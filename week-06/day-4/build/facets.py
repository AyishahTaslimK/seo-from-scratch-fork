# Day 4 - how many URLs can a few filters make, and how many are worth having?
#
# filters is {filter name: [values]}. A visitor can choose at most one value for each.
# In plants (seolab/data/week6/plants.csv), each filter's column holds the values that
# fit that plant, with spaces between them.
#
#   selections(filters) -> list[dict]
#       Every choice of one or more filters, such as {"light": "low", "size": "small"}.
#       Leave out the choice with no filters. The order of the list does not matter.
#
#   make_url(chosen, path="/plants") -> str
#       "/plants?light=low&size=small", with the filter names in alphabetical order.
#
#   matching(plants, chosen) -> list[str]
#       The names, sorted, of the plants that fit EVERY chosen value.
#
#   any_order_count(chosen_list) -> int
#       How many URLs there would be if each choice's filters could appear in any order.
#       A choice of 3 filters makes 3 x 2 x 1 = 6 URLs.
#
#   classify(plants, filters, searches, minimum=3) -> dict
#       {url: label} for every selection. searches are rows with a "filters" column,
#       such as "light=low&size=medium", with its names in alphabetical order. Return
#       the first label that fits:
#         "empty"      no plants match
#         "too few"    fewer than minimum match
#         "no search"  it is in none of the searches
#         "consider"   otherwise
#
# Why "consider" and not "index": someone searches for it, and enough plants match. But
# you may already have a better page for it. The minimum of 3 is the course's choice.

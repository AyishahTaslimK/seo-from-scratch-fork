# Day 2 - turn four messy keyword lists into one clean list.
#
#   clean(text) -> str
#       Lower case, keeping only a-z and 0-9. Everything else becomes a space, and runs
#       of spaces become one, with none at the ends.
#       clean("  Plant   POTS? ") == "plant pots"
#
#   merge(sources) -> dict
#       sources is {source name: [text, ...]}. Returns
#           {clean keyword: sorted list of the sources that had it}
#       Skip any text that is empty after cleaning.
#
#   volume_ranges(rows) -> dict
#       rows have "keyword", "low" and "high" (as text). Returns
#           {clean keyword: (low, high)} as numbers
#       If two rows clean to the same keyword, keep the smallest low and largest high.
#
#   by_volume(ranges) -> list[str]
#       The keywords, with the biggest high first. Ties go in alphabetical order.
#
# Why ranges stay ranges: 100 to 1,000 does not mean 550. Turning a range into one
# number invents precision, and someone will put it in a forecast.

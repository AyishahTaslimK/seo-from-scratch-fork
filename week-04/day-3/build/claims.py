# Day 3 - find claims on a page that its fact sheet does not support.
#
# RISKY is a list of words to look out for, in alphabetical order. Use exactly these:
#     best, cheapest, clinically, cure, free, guaranteed, never, non-toxic, proven,
#     safe, toxic
#
#   numbers(text) -> set[str]
#       Every number, as text, after removing commas: "1,200 pots, 2.5 cm" gives
#       {"1200", "2.5"}. Numbers written as words ("two") do not count.
#
#   risky_words(text) -> list[str]
#       The RISKY words in the text, in RISKY order, ignoring case. Match whole words
#       only, and treat "-" as part of a word: "non-toxic" does not contain "toxic", and
#       "step-free" does not contain "free".
#
#   allowed_facts(facts, path) -> list[str]
#       facts are rows with "page" and "fact". Return the "fact" text of every row whose
#       page is "*" or this path, in order.
#
#   check(text, facts) -> dict
#       facts is a list of text. Returns
#         {"numbers": numbers in none of the facts, smallest first,
#          "words":   risky words in none of the facts, in RISKY order}
#       It must also work when there are no facts.
#
# Why this is only a prompt to look again: it can flag an honest sentence, and it misses
# a false sentence made only of true numbers.

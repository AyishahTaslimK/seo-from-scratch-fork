# Day 3 - group searches that one page could answer.
#
#   shared_results(serps, a, b) -> int
#       How many text results (compared by full URL) searches a and b have in common.
#
#   word_overlap(a, b) -> float
#       Use set(words(...)) on each search, with words from seolab.bench. Divide the
#       number of words in both sets by the number in either set. 0.0 if both are empty.
#
#   cluster(keywords, similarity, minimum) -> dict
#       keywords are in order of importance. similarity(a, b) returns a number.
#       Returns {keyword: head}. Take each keyword in order. Compare it only with the
#       HEADS so far. If the most similar head scores at least minimum, join its group
#       (if two are equally similar, the earlier head). Otherwise, the keyword becomes
#       a head, and its own head is itself.
#
#   score(groups, pairs) -> dict
#       pairs have "a", "b" and "same" ("1" if a person said that one page could answer
#       both searches, otherwise "0"). Returns
#         {"joined_right": same-page pairs you put in one group,
#          "joined_wrong": different-page pairs you put in one group,
#          "missed":       same-page pairs you put in different groups}
#
# Why only the heads: if any member will do, A can join B, and C can join through B,
# when A and C have nothing in common. The group drifts away from its main search.

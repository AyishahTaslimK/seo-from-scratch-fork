# Day 3 - do real visitors get a good experience? Use field data to find out.
#
# seolab.load_csv("week7/field.csv") has one row for each page load, with its values as
# text: template, device, lcp_ms, inp_ms, cls. All of it is invented.
#
# METRICS is {metric: (good limit, poor limit)}, in this order:
#     lcp_ms  2500  4000
#     inp_ms   200   500
#     cls      0.1   0.25
#
#   p75(values) -> number
#       Sort them, and take the one at place ceil(0.75 x how many there are), counting
#       from 1. For 8 values, that is the 6th. Do not average two values.
#
#   rating(metric, value) -> str
#       "good" at or below the good limit, "poor" ABOVE the poor limit, and otherwise
#       "needs improvement".
#
#   groups(rows) -> dict
#       {(template, device): [rows]}, with each group's rows in order. Never mix phones
#       and computers.
#
#   verdict(rows, minimum=75) -> dict or None
#       None if there are fewer rows than minimum. Otherwise, for each metric:
#           {"p75": number, "rating": str}
#       and "passes", which is True only if all three are good:
#           {"lcp_ms": {...}, "inp_ms": {...}, "cls": {...}, "passes": False}
#
# Why the 75th percentile: at least three loads in four were this fast or faster. An
# average can look fine while many visitors wait. The minimum of 75 loads is the
# course's choice. It is not Google's.

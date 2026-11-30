# Day 1 - clicks, impressions, CTR and position, added up the right way.
#
# seolab.load_csv("gsc/queries.csv") gives a list of dicts. Every value is text:
#     period, query, country, device, clicks, impressions, position
# Periods: last_year_before, last_year_after, before and after, 28 days each.
#
#   totals(rows) -> dict
#       {"clicks", "impressions", "ctr", "position"}
#       ctr is total clicks / total impressions. position is weighted by impressions:
#       the sum of (position x impressions) / total impressions.
#       With no impressions, ctr is 0.0 and position is None.
#
#   mean_position(rows) -> float or None
#       The plain average of the position column, counting each row once. None for no
#       rows. It is here so you can see how it goes wrong. Do not report it.
#
#   shared_searches(rows_a, rows_b) -> (rows, rows)
#       Each list, keeping only the rows whose query appears in both lists.
#
# Why: a search seen 10 times and one seen 30,000 times are both one row. Averaging
# the rows gives them an equal say.

# Day 1 - clicks, impressions, CTR and position, added up the right way.
#
# seolab.load_csv("gsc/queries.csv") gives a list of dicts. Every value is text:
#     period, query, country, device, clicks, impressions, position
#
#   summary(rows) -> dict
#       {"clicks", "impressions", "ctr", "position"}
#       clicks and impressions are totals. ctr is total clicks / total impressions.
#       position is weighted by impressions: add up (position x impressions) for every
#       row, then divide by total impressions.
#       With no impressions, ctr is 0.0 and position is None.
#
# First, do it by hand for two rows: 90 impressions at position 2, and 10 at position
# 12. The answer is 3, not 7. Then run "python3 show_totals.py" in this folder.
#
# Why: a search seen 10 times and one seen 30,000 times are both one row. Averaging
# the rows gives them an equal say.

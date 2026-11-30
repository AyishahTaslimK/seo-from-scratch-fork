# Day 1 - what dropped, where, when, and how much of it is the season?
#
# rows come from weekly.csv: week (the date of its Monday), section, device, clicks,
# impressions and position. Every value is text. before and now are lists of weeks.
#
#   last_year(week) -> str
#       The week 364 days earlier, so it still starts on a Monday.
#
#   total(rows, weeks, metric="clicks") -> int
#       The sum of that metric in those weeks. 0 if there are no rows.
#
#   percent(new, old) -> float or None
#       The change from old to new, as a percentage with one decimal place (-12.5 means
#       a fall). None if old is 0.
#
#   compare(rows, before, now) -> dict
#       "change"       the change in clicks from before to now, as a percentage
#       "last_year"    the same change, using last_year() of each of those weeks
#       "unexplained"  clicks now, minus the clicks we expected, rounded to a whole
#                      number. We expect clicks to change as they did last year:
#                      before x (last year's now / last year's before). None if last
#                      year's before is 0
#
#   segments(rows, before, now, names=("section", "device")) -> list
#       (key, compare(...)) for each group. key is a tuple of the values of names. Leave
#       out a group if its "unexplained" is None. Put the lowest "unexplained" first,
#       then order by key.
#
#   metrics(rows, before, now) -> dict
#       "impressions" and "ctr"  the change, as a percentage. CTR is the total clicks
#                                divided by the total impressions
#       "position"               now minus before, with one decimal place. Each average
#                                is weighted by impressions. A higher number is worse
#       Both periods always have impressions.
#
#   first_bad_week(rows, usual_weeks, limit=0.8) -> str or None
#       A week's ratio is its clicks, divided by the clicks in its last_year() week. Skip
#       weeks with no clicks then. "Usual" is the average ratio of usual_weeks. Only look
#       at weeks after usual_weeks. A week is bad if its ratio is below limit x usual.
#       Return the first bad week in the run of bad weeks that lasts until the end, or
#       None. One bad week that recovers does not count.
#
# This finds WHAT changed and WHEN. A date that fits does not prove WHY.

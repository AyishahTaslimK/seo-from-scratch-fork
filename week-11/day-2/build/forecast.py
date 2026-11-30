# Day 2 - a forecast is a range, and you must test it on weeks that it has not seen.
#
# history is a list of weekly clicks, with the oldest first. horizon is how many weeks to
# forecast. history always has at least 60 weeks, and horizon is never more than 52.
#
#   recent(history, horizon) -> list
#       The average of the last four weeks, repeated. This is the method that we compare with.
#
#   seasonal(history, horizon) -> list
#       The clicks from the same weeks last year (52 weeks before each one), times the
#       growth: the last 8 weeks, divided by the same 8 weeks a year earlier.
#
#   error(actual, forecast) -> float
#       For each week, how far the forecast missed by, as a percentage of the actual
#       clicks (never negative). Return the average. No actual value is 0.
#
#   backtest(history, method, horizon=8, first=60) -> list of dicts
#       Start at week number `first`. Forecast the next `horizon` weeks, using only
#       history BEFORE that point. Then move on by `horizon`, while there are enough
#       weeks left to check. Each dict has:
#         "end"    how many weeks the forecast could use
#         "error"  error(actual, forecast)
#         "ratio"  the total actual clicks / the total forecast clicks
#
#   spread(forecast, tests) -> {"low", "expected", "high"}
#       expected is the forecast's total. low and high are that total times the lowest
#       and the highest ratio in tests. Round all three to whole numbers.
#
#   covered(tests, check=4) -> int
#       Take the lowest and highest ratios of all the tests EXCEPT the last `check`. Count
#       how many of the last `check` ratios are between them (or equal to one of them).
#
# Why "spread" and not "95%": it only shows the best and worst past results. With so few
# tests, we cannot say how often it will be right.

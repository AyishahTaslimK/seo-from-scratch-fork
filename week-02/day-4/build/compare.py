# Day 4 - compare like with like: the same weekdays, the same season, the same pages.
#
#   windows(start, days=28) -> dict
#       start is a date such as "2026-10-26". Returns four (first day, last day) pairs
#       as text, each covering that many days:
#         now                 from start
#         previous            the days just before now
#         last_year           now, moved back 364 days (52 whole weeks)
#         last_year_previous  previous, moved back 364 days
#       Raise ValueError unless days is a whole number of weeks.
#
#   page_clicks(pages, period) -> dict
#       {page: clicks as a number} for that period's rows.
#
#   paired(before, after, factor=1.0) -> dict
#       before and after are {page: clicks}. Use only pages that are in both. Compare
#       after with before x factor. Returns three sorted lists of pages:
#           {"up": [...], "down": [...], "same": [...]}
#
#   season_factor(pages, names=("last_year_before", "last_year_after")) -> float
#       Over the pages in both periods: total clicks in the second / total in the first.
#       1.14 means that clicks rose 14% between the same weeks last year.
#
# Why 364 days and not 365: 365 days earlier is a different weekday, and Quillfern is
# busiest at weekends.

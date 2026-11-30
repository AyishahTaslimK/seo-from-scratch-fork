# Day 2 - three tables about the same 28 days, and why they do not agree.
#
#   gsc/daily.csv    date, clicks, impressions      the whole property: the chart totals
#   gsc/queries.csv  period, query, ...             only the searches that are listed
#   gsc/pages.csv    period, page, ...              counted for each page
#
#   in_window(daily, start, days=28) -> list
#       The daily rows from start (a date such as "2026-10-26") for that many days,
#       including start. Use datetime.date and timedelta, not text slicing.
#
#   reconcile(daily, queries, pages) -> dict
#       The three lists already cover the same period. Returns:
#         clicks, impressions       totals from daily
#         query_clicks              total clicks from queries
#         unlisted_clicks           clicks - query_clicks
#         unlisted_share            unlisted_clicks / clicks (0.0 if there are no clicks)
#         page_clicks, page_impressions     totals from pages
#         extra_page_impressions    page_impressions - impressions
#
# Why: two of these tables are right about different things. Rare searches are left
# out of the query rows to protect people's privacy. And when two of your pages appear
# in one results page, that is one impression for the property and two for its pages.

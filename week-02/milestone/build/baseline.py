# Week 2 milestone - the baseline report, from one command.
#
# Copy gsc.py, reconcile.py, segment.py and compare.py into this folder, and import them.
#
#   build(start="2026-10-26") -> str
#       Load gsc/queries.csv, gsc/pages.csv and gsc/daily.csv. Get the dates from
#       compare.windows(start). The "after" rows cover the "now" window, and the
#       "before" rows cover "previous". Return exactly this text, with your numbers in
#       place of the {...} parts, ending with one newline:
#
#       # Search baseline
#
#       {now first} to {now last}, against {previous first} to {previous last}.
#
#       ## Clicks
#
#       {clicks} clicks, {change} on the previous 28 days.
#       Listed searches account for {query clicks}; {unlisted clicks} ({unlisted share}) have no search listed.
#
#       ## Position (listed searches, weighted by impressions)
#
#       All listed searches: {before} to {after}.
#       Searches in both periods: {before} to {after}.
#
#       ## Segments (clicks from listed searches)
#
#       | Segment | Before | After | Change |
#       |---|---|---|---|
#       | non-brand mobile | 1509 | 1224 | -18.9% |      (one row for each segment)
#
#       ## Pages
#
#       Clicks rose on {up} of {pages in both} pages.
#       Last year, page clicks rose {season} between the same weeks. Allowing for that, {adjusted up} pages rose.
#
#       Total clicks and the change come from daily.csv. Changes look like +36.5% or
#       -18.9%. The unlisted share and the season look like 18.2%. Positions have two
#       decimals. Segments are "brand" or "non-brand", then the device in lower case, in
#       compare_segments order.
#       The three long lines above are each one line in the report.
#
#   main(argv=None) -> int
#       python3 baseline.py [--out FILE]    print the report, or write it to FILE
#       Returns 0. Run it only under if __name__ == "__main__".
#
# Why one command: next month's report should be built in the same way as this one.
# If you work it out differently each time, you cannot compare the two.

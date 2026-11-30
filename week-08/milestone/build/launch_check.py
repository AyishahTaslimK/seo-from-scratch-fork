# Week 8 milestone - check markup, stock, shops and languages with one command.
#
# Copy richdata.py, stockstate.py, places.py and hreflang.py into this folder, and import
# them.
#
#   collect() -> list[dict]
#       Rows with "area", "where" and "detail", from four areas in this order:
#         markup    each problem from richdata.check, for each file in
#                   DATA / "week8" / "pages" (DATA is in seolab), in alphabetical order.
#                   where is the file's name without ".html"
#         stock     each problem, for each row of week8/stock.csv. where is its path
#         place     each real difference. where is "leeds profile", and detail is
#                   "name is different"
#         language  each page problem in week8/hreflang.json (where is the page's URL).
#                   Then each pair problem. where is the first URL, and detail looks like
#                   "no return link: https://..." with the second URL
#
#   report(rows) -> str
#       The text ends with one newline, and looks like:
#           # Launch check
#
#           3 to look at: 1 markup, 0 stock, 2 place, 0 language.
#
#           | Area | Where | Detail |
#           |---|---|---|
#           | markup | aloe | not on the page: rating |
#
#   main(argv=None) -> int
#       python3 launch_check.py
#       Prints the report. Returns 0. Use argparse, even though there are no options.
#       Run it only under if __name__ == "__main__".
#
# Why "to look at": a person decides which ones stop a launch. A wrong price is urgent.
# Old FAQ markup usually is not.

# Week 11 milestone - a report that follows the plan, or refuses to give a result.
#
# Copy your day 4 effect.py into this folder, then use "import effect".
# plan is the dict in seolab/data/week11/plan.json. rows come from test_weeks.csv.
#
#   periods(plan, rows) -> (before, after)
#       Two lists of weeks, in order. before is the last before_weeks weeks that come
#       before "starts". after is the first after_weeks weeks from "starts" onwards.
#       Ignore any extra weeks. Return fewer weeks if there are not enough.
#
#   problems(plan, rows) -> list
#       Each one that fits, in this order:
#         "the plan was not written before the test started"   written_on is not before
#                                                              starts
#         "not enough weeks before the test"
#         "the test has not finished"                          not enough weeks after
#         "a pair does not have one test page and one control page"
#
#   decide(plan, low, high) -> str
#       "ship" if low is above 0. Otherwise, "stop" if high is below plan["worthwhile"],
#       and "run again" if it is not.
#
#   report(plan, rows) -> str
#       If there are any problems, raise ValueError with "no result: " and the problems,
#       with "; " between them. Otherwise, return Markdown that includes the hypothesis
#       and these lines exactly, with the real numbers:
#         - Pairs: 35
#         - Before and after, test pages only: +12.7%. This is not the effect, because it includes the season.
#         - Effect compared with the control pages: +4.9%
#         - Effects that the data does not rule out: -1% to +12%
#         - Smallest effect worth shipping: +5%
#         - Decision: **run again**
#       Then say: "This result is only about these pages, this change and these weeks."
#
#   main() -> 0
#       Prints the report for the two given files, when you run this file.

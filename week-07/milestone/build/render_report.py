# Week 7 milestone - one report on what scripts, phones and real visits do to a site.
#
# Copy renderdiff.py, parity.py, vitals.py and waterfall.py into this folder, and import
# them.
#
#   page_rows() -> list[dict]
#       For each page in seolab.recorded.PAGES, in order, first one row for each risk
#       (raw against mobile):
#           {"page": path, "check": "script", "detail": the risk}
#       then one row for each part that is missing on phones, in the order that
#       missing_on_mobile gives them:
#           {"page": path, "check": "phone", "detail": "4 links missing"}
#
#   speed_rows() -> list[dict]
#       One row for each (template, device) in week7/field.csv, in alphabetical order:
#         template, device
#         loads    the number of rows, as a number
#         verdict  "pass", "fail" or "too few"
#         problem  each metric that is not good, with its p75 in :g format, such as
#                  "lcp_ms 3904". Separate them with ", ". "-" if there are none
#         lab      first_fix() for this template's "phone" run in week7/lab.json, but only
#                  if this is the mobile row and lcp_ms is not good. Otherwise, or if
#                  there is no run or no first fix, "-"
#
#   report(pages, speeds) -> str
#       The text ends with one newline, and looks like:
#           # Rendering and speed
#
#           ## Pages
#
#           | Page | Check | Detail |
#           |---|---|---|
#           | /plants | phone | 4 links missing |
#
#           ## Speed (75th percentile, from real visits)
#
#           | Template | Device | Loads | Verdict | Problem | Look first at |
#           |---|---|---|---|---|---|
#           | product | mobile | 200 | fail | lcp_ms 3904 | load delay |
#
#   main(argv=None) -> int
#       python3 render_report.py
#       Prints the report. Returns 0. Use argparse, even though there are no options.
#       Run it only under if __name__ == "__main__".
#
# Why "look first at" only for LCP: these lab runs time how the page loads. They cannot
# explain a slow tap (INP) or a page that moves (CLS).

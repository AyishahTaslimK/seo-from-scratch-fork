# Week 1 milestone - a stage report for any list of pages, from one command.
#
# Copy explain.py into this folder first, and import diagnose from it.
#
#   diagnose_rows(bench, rows) -> list[dict]
#       rows come from load_csv: url, query, impressions and clicks (the last two are
#       text, so turn them into numbers). For each row, get bench.page(url) and
#       bench.position(query, url), and pass them to diagnose().
#       Returns {"url", "query", "stage", "reason"} dicts, sorted by stage in the order
#       crawl, index, rank, click, none. Rows with the same stage keep their order.
#
#   report(rows) -> str
#       rows come from diagnose_rows. The text ends with one newline, and looks like:
#           # Stage report
#
#           12 pages: 5 crawl, 3 index, 1 rank, 1 click, 2 none.
#
#           | Page | Search | Stage | Reason |
#           |---|---|---|---|
#           | https://... | self watering plant pots | crawl | not found |
#       Always list all five stages in the counts, even when one is 0.
#
#   main(argv=None) -> int
#       python3 stage_report.py CSV
#       Prints the report for that file (use argparse, and pass the path to
#       seolab.load_csv). Returns 0. Run it only under if __name__ == "__main__".
#
# Why a command: on Friday it runs on a list of pages you have not seen.

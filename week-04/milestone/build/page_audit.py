# Week 4 milestone - one command that says which pages to look at, and why.
#
# Copy onpage.py, coverage.py, claims.py and inventory.py into this folder, and import
# them.
#
#   audit(pages, briefs, facts) -> list[dict]
#       pages is {url: html}. briefs comes from load_json("week4/briefs.json"), whose
#       keys are paths. facts are the rows of seolab/facts/business.csv. Each result is
#           {"url", "check", "detail"}
#       Take the URLs in alphabetical order. For each one, add these, in this order:
#         "on-page"      each problem from onpage.check(pages)
#         "unanswered"   each missing question, for pages with a brief
#         "check claim"  for pages with a brief, each unsupported number and then each
#                        word, checked in the page's main text
#         "alt text"     such as "1 missing", if any image has no alt attribute
#       After all the pages, for each pair from similar_pairs, add
#         "similar"      on its first URL, with the detail "{second url} ({score})".
#                        Give the score two decimals
#       Other pages have no fact list yet, so checking their claims would flag every
#       price. That is why claims are only checked on pages with a brief.
#
#   report(rows) -> str
#       The text ends with one newline, and looks like:
#           # Page audit
#
#           2 things to look at on 1 pages.
#
#           | Page | Check | Detail |
#           |---|---|---|
#           | https://... | on-page | no description |
#           | https://... | alt text | 1 missing |
#
#   main(argv=None) -> int
#       python3 page_audit.py [FOLDER ...]
#       Build Bench(web2(*folders)), audit every indexed page on quillfern.example, and
#       print the report. Returns 0. Run it only under if __name__ == "__main__".
#       FACTS, the folder with business.csv, is in seolab.check_page. It is the only
#       thing to import from there.
#
# Why "things to look at" and not "errors": a person decides which ones matter.

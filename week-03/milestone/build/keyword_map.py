# Week 3 milestone - from raw keyword files to a keyword map, in one command.
#
# Copy intent.py, expand.py, cluster.py and map_pages.py into this folder, and import
# them.
#
#   build() -> list[dict]
#       1. Merge the four files in keywords/: search_console.csv (its column is
#          "query"), suggestions.csv ("suggestion"), volumes.csv and competitors.csv
#          ("keyword").
#       2. Take the keywords in by_volume() order. Keep those that are in your merged
#          list and have a results page in serps.json.
#       3. Cluster them by shared results, with a minimum of 4.
#       4. Use keywords/query_pages.csv for the pages, competing pages and gaps.
#       Return one dict for each group, in the order its head appears in step 2:
#         group     the head
#         intent    the label() of the head's results page
#         searches  how many searches are in the group
#         low, high the HEAD's volume range. Do not add ranges together: close variants
#                   may already be counted in one another
#         pages     all the competing pages, or else the page with the most impressions
#                   (ties in alphabetical order), or "" if there is none. Separate
#                   several pages with spaces
#         action    "gap" if there is no page, "review" if pages compete, or else "keep"
#
#   main(argv=None) -> int
#       python3 keyword_map.py --out FILE
#       Writes build() to FILE as a CSV with those columns in that order (--out is
#       required). Returns 0. Run it only under if __name__ == "__main__".
#
# Why "gap" and not "new page": the command cannot tell whether a page is missing or
# just lost. Week 1's stage report can. Run that before anyone writes a page.

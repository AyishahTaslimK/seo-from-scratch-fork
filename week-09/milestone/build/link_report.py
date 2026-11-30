# Week 9 milestone - one link report that shows its own mistakes.
#
# Copy backlinks.py, linkrisk.py, linkgap.py and reclaim.py into this folder, and import
# them.
#
#   collect() -> dict
#       "links", "sites"           how many unique links and sites there are
#       "largest", "largest_links" the first site in by_site(), and its number of links
#       "flagged"                  what flags() returns
#       "review"                   review(), using week9/sites.csv. Use site() to turn
#                                  its names into the same form as the flagged sites
#       "prospects"                by_fit(prospects(...)) for week9/gap.csv
#       "broken"                   opportunities(), using week9/targets.csv
#
#   report(data) -> str
#       The text ends with one newline. Each sentence below is on one line, and the
#       first two go on the same line:
#
#       # Link report
#
#       212 links from 19 sites. plantpartners.example has 180 of them (85%).
#
#       ## For a person to check
#
#       10 sites flagged: 5 problems and 5 false alarms. The flags missed 1.
#
#       | Site | Reasons | A person found |
#       |---|---|---|
#       | dailyguestposts-1.example | sales words | a problem |
#       | schoolblogs-1.example | same day and words | no problem |
#       | homestylejournal.example | not flagged | a problem |
#
#       ## Prospects, by fit
#
#       | Site | Topic | Rivals |
#       |---|---|---|
#
#       ## Broken targets
#
#       | Page | Sites | Action |
#       |---|---|---|
#
#       The first table has the flagged sites, then the missed ones. Put ", " between a
#       site's reasons. If nobody has judged a flagged site, say "not checked". A row in
#       the other two tables has a prospect's site, topic and rivals, or a broken
#       target's path, sites and action. Show the share with no decimals.
#
#   main(argv=None) -> int
#       python3 link_report.py
#       Prints the report. Returns 0. Use argparse, even though there are no options.
#       Run it only under if __name__ == "__main__".
#
# Why show false alarms and misses: if a report lists only its flags, people may treat
# them as proof. This one shows how often they are wrong.

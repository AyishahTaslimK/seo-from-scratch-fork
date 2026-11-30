# Day 4 - one audit for any site: find symptoms, group them by cause, and rank them.
#
# First copy fetchlog, statuses, directives, canonicals, onpage and richdata into this
# folder. One cause is ONE THING THAT SOMEBODY CHANGES. That thing is its "change":
#
#   cause             its change
#   "blocked"         the robots rule that decided it, such as "disallow: /guides/re"
#   "noindex"         the page's URL
#   "broken page"     the URL that fails, at the end of any redirects
#   "redirect loop"   the first URL in the loop, in alphabetical order. Leave out any URL
#                     that only leads to the loop. For too many redirects, use them all
#   "redirect chain"  the last URL that redirects (the extra stop)
#   "wrong redirect"  the last URL, where people end up
#   "canonical"       the URL that the canonical names
#   "duplicate title" the title, in lower case
#   "no links"        the page's URL
#   "structured data" the folder that the pages are in: "/plants" for /plants/aloe, and
#                     "/" for /plants. Pages in a folder usually share a template
#
#   url_faults(web, url) -> list of (cause, change)
#       Uses statuses.classify and follow. If the last status is 0, return [], because
#       nobody fetched that page. If the URL loops, has too many redirects, or fails,
#       return only that. Otherwise return each one that fits, in this order:
#         "redirect chain"   more than one redirect
#         "wrong redirect"   it redirects to the home page, or the last part of its path
#                            shares no words with the last page's title, h1s and path.
#                            Use words() from seolab.bench
#
#   symptoms(bench, site) -> sorted list of (cause, change, url), without repeats
#       Look at each URL in bench.records that starts with https://<site>/.
#       "Listed" means that it is in bench.sitemap_urls(site).
#         - Blocked: add "blocked" if it is listed. Either way, go to the next URL.
#         - Status 0: nobody fetched it, so go to the next URL.
#         - Add each of its url_faults once for every page on the site that links to it
#           (but not itself), and once for the URL itself if it is listed. If it has a
#           fault or redirects, go to the next URL.
#         - page_rules has "noindex": add it if the URL is listed. Either way, go to the
#           next URL.
#         - "canonical": canonicals.problem finds one other than "no canonical" or
#           "target has status 0".
#         - "no links": it is listed, it is not the home page, no other page on the site
#           links to it, and "redirect" is not in its found_by.
#         - "structured data": richdata.check finds anything.
#         - "duplicate title": collect its title, ignoring case, if its canonical is
#           itself or missing, and the bench gives no duplicate_of. Add this for each URL
#           whose title is shared. Ignore empty titles.
#
#   causes(found) -> list of {"cause", "change", "urls"}
#       Group by cause and change, and sort by them. urls is sorted, without repeats.
#       Then join causes: a "no links" page belongs to another cause if its parent page
#       (its URL up to its last "/") is the change of a "broken page", or is one of the
#       urls of "blocked". Crawlers cannot read that parent, so they cannot see its
#       links. Add the page to that cause's urls, and remove its "no links".
#
#   rank(found, scores=SCORES) -> list
#       scores is {cause: (impact, confidence, effort)}. Copy each row and add "score":
#       impact x confidence / effort. Put the highest score first, then the most urls,
#       then order by cause and change. Do not change the rows you were given. Use this:
#
# SCORES = {"blocked": (3, 3, 1), "noindex": (3, 2, 1), "broken page": (3, 3, 2), "redirect loop": (2, 3, 1),
#           "redirect chain": (1, 3, 1), "wrong redirect": (2, 1, 1), "canonical": (3, 2, 1),
#           "duplicate title": (2, 2, 2), "no links": (2, 2, 1), "structured data": (1, 2, 1)}
#
#   save(rows, path)
#       Writes a CSV file with these columns:
#         cause, change, urls (with a space between them), evidence, owner, fix, check
#       evidence is "seen on N URLs". Leave the last three empty for a person to write.
#
#   main(argv=None) -> 0
#       python3 kit.py SITE [--folder FOLDER] [--save FILE]
#       Uses Bench(FakeWeb(FOLDER)), or Bench(web2()) if there is no folder. Prints
#       "42 symptoms, 25 candidate causes. A person decides which are faults." (with the
#       real numbers), then one line for each ranked cause, with its score, cause, change
#       and number of URLs. With --save, also saves them.
#       Run it under: if __name__ == "__main__": sys.exit(main())

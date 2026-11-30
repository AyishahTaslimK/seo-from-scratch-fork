# Day 3 - test a redirect map before the move.
#
#   needed(old_urls) -> list of paths
#       old_urls are rows of old_urls.csv. Keep the path, in the same order, if it is in
#       the sitemap ("yes"), or it has any log hits, linking sites or clicks. An empty
#       "clicks" means that Search Console has no row for it. Treat it as 0 here.
#
#   check(old_urls, redirects, new_pages) -> dict
#       redirects are rows with old, new and status. new_pages are rows with path and
#       title, and they all return 200. Returns {path: problem} for the needed paths
#       only, in the same order. Leave out any path without a problem.
#
#       If a path has no rule, it is "no rule", unless the new site has a page at the
#       same path. If its rule has status 404 or 410, it has gone on purpose, so that is
#       fine. Otherwise, follow its rules to the end. Stop at a path without a rule, or
#       at one with a 404 or 410 rule. Use the first problem that fits:
#         "loop"               it comes back to a path that it has already been to
#         "target is missing"  the last path is not on the new site
#         "chain"              it takes more than one redirect
#         "temporary"          its own status is not 301 or 308
#         "check the match"    it ends at the home page, or its old title shares no
#                              words with the last page's title. Use words() from
#                              seolab.bench
#
# Why "check the match" and not "wrong": two titles can share a word and have different
# jobs. They can also do the same job with different words. A person must compare them.

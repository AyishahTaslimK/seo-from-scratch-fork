# Day 4 - is each change live, and what else changed with it?
#
# Copy directives.py from week 5. before and after are copies of a site, as FakeWebs.
# Each change has: url (a path or a full URL), what, was and now. Every value is text.
#
#   signals(web, url) -> dict or None
#       What a crawler gets from this URL. None if the status is 0, because nobody
#       fetched it. Do not follow redirects. Every value is text, or "" if there is none:
#         "status"       such as "200"
#         "redirect"     for a 3xx status with a Location, the full URL that it names
#         "title", "description"
#         "h1"           every h1, with " | " between them
#         "canonical"    as a full URL
#         "robots"       all of page_rules' rules, from the HTML and the header, in
#                        alphabetical order, with ", " between them
#       Remove extra spaces from the ends of title, description and h1.
#
#   result(before, after, change) -> str
#       before and after are signals for the change's URL. Use the first that fits:
#         "not fetched"           before or after is None
#         "check by hand"         what is not one of the signals above
#         "wrong starting point"  before does not match "was", so what we wrote down
#                                 was wrong, or somebody else changed it
#         "delivered"             after matches "now"
#         "not delivered"         anything else
#
#   side_effects(before, after, url, changes) -> list of (what, before, after)
#       Each signal that changed on this URL, but was not planned FOR THIS URL. Use the
#       order above. A plan for another URL does not count. url is written as it is in
#       changes. If a redirect was planned and the URL now redirects, its other signals
#       are meant to change, so return []. Also return [] if before or after is None.
#
#   check(before_web, after_web, site, changes) -> list of dicts
#       One row for each change, in order, with: url and what (as they are in the
#       change), result and side_effects. Add https://<site> to a path.
#
#   main(argv=None) -> 0, or 2 if it does not get four arguments
#       python3 delivery.py BEFORE_FOLDER AFTER_FOLDER SITE CHANGES.csv
#       Prints each result, its URL and what, then each side effect, starting with
#       "NOT PLANNED:". Use load_csv with the full path: str(Path(...).resolve()).
#       Run it under: if __name__ == "__main__": sys.exit(main())

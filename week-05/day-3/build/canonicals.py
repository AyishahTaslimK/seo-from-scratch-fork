# Day 3 - does each canonical point to a page that search engines can use?
#
# Copy your day 1 directives.py into this folder, and import page_rules from it.
#
#   declared(html, url) -> str or None
#       The page's <link rel="canonical">, as a full URL. None if there isn't one, or if
#       its href is empty.
#
#   first_h1(html) -> str
#       The first h1's text, in lower case. "" if there isn't one.
#
#   problem(web, robots_text, url) -> str or None
#       Fetch url and find its canonical, the target. Return the first that fits:
#         "no canonical"                     it has none
#         None                               the target is this URL
#         "target is blocked"                Googlebot may not crawl the target. Check the
#                                            target's path, or "/" if it has none, with
#                                            seolab.robots
#         "target redirects"                 its status is from 300 to 399
#         "target has status 404"            it is anything else but 200. Give the number
#         "target is noindex"                its page rules include noindex
#         "target has a different canonical" the target's own canonical is neither
#                                            missing nor the target itself
#         "target may be a different page"   the two pages' first h1s are different
#         None                               otherwise
#       Our rule about h1s is only a hint. Look at both pages before you decide.
#
# Why check the target: a canonical is a suggestion about which URL to show. If that
# URL cannot be shown, you may have asked for neither of them.

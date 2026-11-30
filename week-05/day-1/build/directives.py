# Day 1 - read a page's indexing rules, and find the ones no crawler can read.
#
# "agent" is the crawler whose rules you want, in lower case.
#
#   meta_rules(html, agent="googlebot") -> set[str]
#       The rules in every <meta> named "robots" or named after the agent, ignoring
#       case. Split on commas, strip the spaces and make them lower case. Replace the
#       rule "none" with "noindex" and "nofollow", because that is what it means.
#
#   header_rules(value, agent="googlebot") -> set[str]
#       The rules in an X-Robots-Tag value, split and tidied in the same way. A part
#       such as "otherbot: noindex" names a crawler. That part, and the parts after it,
#       are for that crawler, until another crawler is named. Parts before any name are
#       for every crawler. Keep only the rules for this agent or for every crawler.
#       Four rules have their own colon and do not name a crawler: max-snippet,
#       max-image-preview, max-video-preview and unavailable_after.
#         "nofollow, otherbot: noindex, nosnippet, googlebot: max-snippet:20"
#         gives {"nofollow", "max-snippet:20"}
#       An unavailable_after date with a comma in it is out of scope.
#
#   page_rules(response, agent="googlebot") -> set[str]
#       Both together. The header, if there is one, is in response.headers under
#       "x-robots-tag".
#
#   unreadable_noindex(web, robots_text, urls) -> list[str]
#       The URLs, in the order given, that Googlebot may not crawl (use seolab.robots,
#       and include any query string) and whose page rules include "noindex". You can
#       fetch them because you are the site's owner. Googlebot cannot.
#
# Why: a crawler must fetch a page to see its noindex. If you block the page, its URL
# may still appear in results.

# Day 1 - what does a page need a script to show?
#
# seolab.recorded has PAGES and load(path, version). "raw" is the HTML the server sends
# to a phone. "mobile" is the same page after its scripts have run.
#
#   read(html, url) -> dict
#       "noindex"    True if the <meta name="robots"> contains noindex, ignoring case
#       "canonical"  its full URL, or None if there is no canonical link
#       "words"      a set of the words in <main> (or the whole page, if there is no
#                    <main>), using seolab.bench.words
#       "links"      a set of the full URLs of every <a> with an href in that part
#       "scripts"    how many tags there have an onclick, not counting an <a> that also
#                    has an href
#
#   missing_share(raw, rendered) -> float
#       Both come from read(). The share of the rendered page's words that are not in
#       the raw page. 0.0 if the rendered page has no words.
#
#   risks(raw_html, rendered_html, url) -> list[str]
#       All of these that fit, in this order:
#         "a script removes noindex"          only the raw page has a noindex
#         "a script adds noindex"             only the rendered page has one
#         "a script changes the canonical"    the two canonicals are different
#         "most text needs a script"          missing_share is 0.5 or more
#         "links need a script"               the rendered page has links that the raw
#                                             page does not
#         "some choices are not links"        "scripts" is above 0 on the rendered page
#
# Why these are risks and not faults: Google can run scripts. But rendering can fail,
# not every crawler does it, and Google may not render a page whose raw HTML has a
# noindex. The limit of 0.5 is the course's choice.

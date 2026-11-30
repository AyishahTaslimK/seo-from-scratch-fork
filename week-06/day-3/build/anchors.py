# Day 3 - which links can a crawler follow, and what do they say?
#
# GENERIC is a set of link texts that say nothing about the next page. Use exactly:
#     click here, here, learn more, more, read more, see product
#
#   anchor_text(a) -> str
#       a is a Beautiful Soup <a> tag. Return the first of these with any text: the
#       tag's own text, the alt text of its images (joined with spaces), or its title
#       attribute. Otherwise "". Strip spaces from both ends.
#
#   read_links(html, url) -> dict
#       {"links": [(full url, anchor text), ...], "scripts": number}
#       "links" holds every <a> that has an href, unless it starts with "javascript:"
#       (ignoring case). "scripts" counts every other tag that has an onclick, plus
#       every "javascript:" link. An <a> with a real href and an onclick is a normal
#       link. Leave out an <a> that has neither.
#
#   check(pages) -> list[tuple]
#       pages is {url: html}. Returns (url, target, problem), in page URL order. For each
#       page, first give these, in page order:
#         "empty"    the link has no anchor text
#         "generic"  its text is in GENERIC, ignoring case
#       Then give (url, None, "script") once for each one that read_links counted.
#
#   same_text(links) -> dict
#       links are (from, to, text). Returns {text in lower case: [targets, sorted]} for
#       each text that leads to more than one page. Ignore empty text and any spaces at
#       either end. Put the texts in alphabetical order.
#
# Why: link text tells people and search engines what is on the next page. "Read more"
# could be about anything.

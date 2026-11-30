# Day 4 - what to look at when you review every page on a site.
#
#   main_text(html) -> str
#       The text of <main>, or of the whole page if there is no <main>.
#       Use get_text(" ", strip=True).
#
#   updated(html) -> datetime.date or None
#       The date in the first <time> that has a datetime attribute.
#
#   images(html) -> dict
#       {"total", "missing", "empty"} for every <img>. "missing" has no alt attribute at
#       all. "empty" has one with nothing in it, such as alt="". Empty is correct for an
#       image that is only decoration, so keep the two counts separate.
#
#   overlap(a, b) -> float
#       Turn each text into a set of shingles: every three words in a row, in lower case,
#       from split(). Divide the number of shingles in both by the number in either. 0.0
#       if neither text has any.
#
#   similar_pairs(texts, minimum=0.35) -> list
#       texts is {url: text}. Returns (first url, second url, overlap) for each pair that
#       scores at least minimum. In each pair, the URLs are in alphabetical order. Put
#       the highest overlap first, with ties in order of the first URL, then the second.
#
# Why no score decides anything: an old page can still be true, and pages with different
# words can still be copies of one empty idea.

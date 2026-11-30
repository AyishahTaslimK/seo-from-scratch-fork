# Day 4 - read a recorded results page.
#
# seolab.load_json("serps.json") is {search: blocks}. blocks is a list, from the top of
# the page down. Each block has a "kind": "text" for an ordinary result, or "ad",
# "ai_answer", "products", "images", "questions" or "local". A text block also has a
# "url" and a "page" type. All of it is invented.
#
#   above_first_text(blocks) -> list[str]
#       The kinds above the first text result, from the top. If there is no text
#       result, every kind on the page.
#
#   kind_counts(serps) -> dict
#       {kind: number of results pages with at least one}. The most common first; ties
#       in alphabetical order.
#
#   text_position(blocks, url) -> (int, int) or None
#       (its position among the text results only, its place among all the blocks),
#       both counted from 1. None if the URL is not there.
#
# Why: "we are number one" can mean two different things, and neither number here is
# Search Console's position. There, ads take no position, but most other results with a
# link do. Its rules: support.google.com/webmasters/answer/7042828

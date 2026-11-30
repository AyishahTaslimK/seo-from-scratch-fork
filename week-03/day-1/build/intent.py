# Day 1 - label a search by what its results page shows.
#
# seolab.load_json("serps.json") is {search: blocks}, as in week 1 day 4. Each "text"
# block has a "page" type. Keep this table in a dict called TYPE_INTENT:
#     guide, forum       "learn"
#     category, product  "buy"
#     place              "visit"
#     home               "go"      (the person wants one particular site)
#
#   intent_counts(blocks) -> dict
#       {intent: number of text results}. Leave out intents with none.
#
#   label(blocks, clear=7) -> str
#       Check in this order:
#         any "local" block                                        "visit"
#         the first text result's page type is "home"              "go"
#         one intent has at least `clear` text results             that intent
#         otherwise                                                "mixed"
#
# Why the results and not the words: the results show what a search engine thinks
# people want. The words "plant gifts" do not say whether someone wants ideas or a shop.

# Day 4 - do the language versions of a page agree with each other?
#
# seolab.load_json("week8/hreflang.json") is
#     {page URL: {"canonical": URL, "alternates": [[code, URL], ...]}}
#
# LANGUAGES = {"de", "en", "fr", "ga", "uk"} and
# REGIONS = {"AT", "DE", "FR", "GB", "IE", "US"} are SHORT lists for this course. Real
# sites need all of ISO 639-1 and ISO 3166-1 alpha-2. "uk" is a language: Ukrainian.
#
#   code_problem(code) -> str or None      ignore case
#       "x-default" is fine. Otherwise, a code is a language, or a language, "-" and a
#       region. Return "unknown language", "unknown region" or None. Check the language
#       first. "en-" has an unknown region. Codes with a script, such as zh-Hant, are
#       not covered.
#
#   page_problems(url, page) -> list[str]
#       For each alternate, in order:
#         "en-UK: unknown region"     the code, then its problem
#         "de: not a full URL"        if the URL does not start with http:// or https://
#                                     followed by a host
#       Then, in this order:
#         "does not list itself"      url is not in the alternates. An x-default does not
#                                     count
#         "uses a code twice"         ignore case
#         "has a different canonical" the page's canonical is not url
#
#   pair_problems(pages) -> list[tuple]
#       For each page, in order, take each different URL in its alternates, in
#       alphabetical order. Leave out the page itself. Return
#         (page, target, "not in our list")  if target is not in pages
#         (page, target, "no return link")   if target does not list the page
#       Here, an x-default does count as a link.
#
# Why check pairs: Google ignores the tags if two pages do not point to each other.
# Looking at one page at a time can never show that.

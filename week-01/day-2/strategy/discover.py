# Day 2 - compare the lists of URLs that a site owner can get.
#
#   only_in_first(first, second) -> list[str]
#       The URLs that are in first and not in second. Each URL once, sorted.
#       only_in_first(["b", "a", "b", "c"], ["c"]) == ["a", "b"]
#
#   in_neither(owned, linked, sitemap) -> list[str]
#       The URLs in owned that are in neither linked nor sitemap. Each once, sorted.
#
# When it works, run "python3 show_lists.py" in this folder, then write ORPHANS.md.
#
# Why: a search engine can only use the pages it finds. The owner is the one person
# with the full list, so only the owner can see which pages are missing.

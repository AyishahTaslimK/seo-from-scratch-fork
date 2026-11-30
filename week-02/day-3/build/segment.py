# Day 3 - break a total into segments, and find what it hid.
#
#   is_brand(query, names=("quillfern",)) -> bool
#       True if the search contains any of the names, ignoring case.
#
#   segment(rows, key) -> dict
#       key is a function that takes a row and returns its segment name, for example
#       lambda row: row["device"]. Returns
#           {segment name: {"clicks": total, "impressions": total}}
#
#   compare_segments(before, after, key) -> list[dict]
#       before and after are lists of rows. One dict for each segment in either list:
#           {"segment", "before", "after", "change", "percent"}
#       before and after are its clicks (0 if it is missing), change is after - before,
#       and percent is change / before, or None when before is 0.
#       Biggest fall first. For ties, sort by the segment name as text.
#
# Why: a search for "quillfern" comes from someone who already knows the shop. Mix it
# with everyone else's searches, and a radio mention looks like good SEO.

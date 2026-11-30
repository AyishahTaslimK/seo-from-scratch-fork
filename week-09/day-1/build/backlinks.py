# Day 1 - who links to us? Count sites as well as links.
#
# seolab.load_csv("week9/backlinks.csv") has source, target, anchor, rel, first_seen and
# status. All of it is invented.
#
#   site(url) -> str
#       The last two parts of the host, in lower case, without any port:
#       "https://WWW.shop.example:443/a" gives "shop.example".
#       This works for our data. On real sites, it would treat every ".co.uk" site as
#       one. A real tool needs the Public Suffix List.
#
#   clean_url(url) -> str
#       Make the scheme and host lower case, use "/" if there is no path, and remove any
#       "#fragment". Keep the path's capitals and the query string.
#
#   unique(rows) -> list
#       Keep the first row for each combination of cleaned source, cleaned target and
#       anchor (ignore its case and any spaces at the ends). Keep their order.
#
#   followed(rel) -> bool
#       False if rel includes nofollow, sponsored or ugc, ignoring case. Values can be
#       separated by spaces or commas. "noopener" is not one of the three.
#
#   by_site(rows) -> dict
#       Using unique(rows), {site: {"links": number, "followed": number,
#                                   "targets": set of cleaned target URLs}}
#       Most links first, with ties in alphabetical order. Count lost links too: their
#       status only matters on Thursday.
#
# "Followed" here only means that a link has none of those three values. It does not
# show that Google counts the link.

# Day 1 - is it really Googlebot? Check the address, not the name.
#
#   read_log(text) -> list of dicts
#       Reads lines in the "combined" log format, such as:
#         192.0.2.1 - - [02/Nov/2026:00:53:07 +0000] "GET /plants HTTP/1.1" 200 902 "-" "Mozilla/5.0"
#       Each dict has: ip, when, method, path, status (a number) and agent.
#       The size may be "-". Skip any line that does not fit the format.
#
#   in_ranges(ip, ranges) -> bool
#       ranges has the same shape as Google's published file: ranges["prefixes"] is a
#       list of {"ipv4Prefix": "..."} or {"ipv6Prefix": "..."}. Use the standard
#       library's ipaddress module.
#
#   dns_check(ip, dns) -> str
#       dns is a dict of invented answers: dns["reverse"][ip] is a host name, and
#       dns["forward"][host] is a list of IP addresses. Either answer may be missing.
#       First put the host name in lower case, and remove a dot from its end.
#         "no reverse DNS"       there is no host name
#         "wrong domain"         the name does not end with ".googlebot.com"
#         "does not lead back"   the name's forward answer does not include this IP
#         "confirmed"            it does
#
#   verdict(row, ranges, dns) -> str
#       "other"           the user agent does not say Googlebot (ignore case)
#       "in the ranges"   its IP is in the ranges
#       otherwise, what dns_check says
#
#   is_verified(row, ranges, dns) -> bool
#       True for "in the ranges" and "confirmed".
#
# Why .googlebot.com and not any Google domain: other Google services let users fetch
# pages, and a user can choose the name that they send. They are from Google, but they
# are not Googlebot.

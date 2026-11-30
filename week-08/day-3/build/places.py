# Day 3 - which shop details are really different, and which just look different?
#
# seolab.load_csv("week8/places.csv") has shop, source, name, address, phone and hours.
# The "owner" row for each shop is correct.
#
# FIELDS is ["name", "address", "phone", "hours"].
#
#   clean_text(text) -> str       for names and addresses
#       Lower case, with "&" as "and". Keep only words made of a-z and 0-9, with one
#       space between them. Change the word "rd" to "road".
#
#   clean_phone(text) -> str      for UK numbers
#       Keep only the digits. If they start with 44, change that to a 0, and remove any
#       extra 0 after it: "+44 (0)113 496 0123" gives "01134960123".
#
#   clean_hours(text) -> str
#       Lower case, with "–" (a long dash) as "-", and no spaces.
#
#   differences(rows, cleaned=True) -> list[tuple]
#       (shop, source, field) wherever a row does not match its shop's owner row. Keep
#       the rows in order, and the fields in FIELDS order. Leave out the owner rows.
#       With cleaned=False, compare the text exactly as it is.
#
# Why clean first: "+44 113..." and "0113..." can be the same number. Fixing differences
# that do not matter hides the ones that send people to the wrong place.

# Day 3 - which sites link to our competitors and not to us? Which might suit our readers?
#
# seolab.load_csv("week9/gap.csv") has site, topic, relevant ("yes" or "no", as a person
# decided), and the number of links to podmarsh, stemwright and quillfern.
#
#   prospects(rows, ours="quillfern", rivals=("podmarsh", "stemwright")) -> list[dict]
#       The sites that link to at least one rival and never to us. Keep their order.
#         {"site", "topic", "relevant": True or False,
#          "rivals": how many rivals the site links to,
#          "links":  its total links to them}
#
#   by_links(found) -> list      most links first, with ties in site order
#   by_fit(found) -> list        only the relevant ones: those that link to most rivals
#                                first, with ties in site order
#       Neither one changes the list that it is given.
#
# Why compare them: one site can repeat a link hundreds of times. More rivals suggests
# that a site covers this topic. But a person still has to check who owns it, and
# whether its readers would want what we have.

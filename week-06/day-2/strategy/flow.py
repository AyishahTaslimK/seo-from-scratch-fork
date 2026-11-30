# Day 2 - one round of PageRank on a small site.
#
#   one_round(ranks, links, damping=0.85) -> dict
#       ranks is {page: its rank now}. links is {page: [pages it links to]}. In today's
#       site, every page has at least one link and never lists the same page twice.
#       1. Give every page (1 - damping) / number of pages.
#       2. Each page shares damping x its rank equally between the pages it links to.
#          Add each share to the page that receives it. Use the OLD ranks for this.
#       Returns the new ranks. Do not change the dict you were given.
#
# Work out the first round on paper first. Then run "python3 show_flow.py" in this
# folder.

# Project 1 - repair Quillfern's site with a script that you can run again.
#
# What the site needs is in seolab/data/week6/repair.json. The owner has approved all of
# the wording in seolab/data/week6/approved.json. Use it exactly, and write nothing new.
# You may import your own code from weeks 1 to 6: copy the files into this folder.
#
#   repair(source, out) -> None
#       source and out are folders (text or Path). source holds quillfern.example/, a
#       full copy of the site made by seolab.copy_site.
#       - Raise FileExistsError if out already exists. Never change source.
#       - Copy source to out, then repair only the copy.
#       - seolab.repair_check.check(out) must find no problems.
#       - Running repair on your own output must give files with the same contents.
#
#   main(argv=None) -> int
#       python3 repair.py SOURCE OUT
#       Returns 0. Run it only under if __name__ == "__main__".
#
# Things to know:
#   - Deleting a page from the copy does not remove it. The older copy underneath then
#     shows through. Set its status or redirect in _server.json. A redirect wins over a
#     status, and both win over a page file.
#   - The owner says that all the sales have ended for good, so their redirects are
#     permanent. They also say that the fiddle leaf fig, large monstera, glazed pots and
#     pair of pothos are separate products on sale, and should be found.
#   - _server.json stands in for a login: return 401 for the private pages. On a real
#     site, 401 alone is not a login system.
#   - /plants/calathea and /guides/ask have server errors that hosting must fix. Leave
#     both errors, and the links to those pages, as they are. Report them in RESULTS.md.
#   - Write the sitemap last, from the pages that your repaired copy has in the index. We
#     do not know when each page changed, so leave out lastmod.
#   - Change one thing at a time, and run this after each change:
#         python3 -m seolab.repair_check OUT
#
# Why a new copy: if a repair goes wrong, you still have the site you started with.

# Given - runs your discover.py on Quillfern's lists.

from discover import in_neither, only_in_first

from seolab.bench import Bench

SITE = "quillfern.example"


def lists():
    """(owned, linked, sitemap): every page file, every URL Quillfern links to, every sitemap URL."""
    bench, home = Bench(), f"https://{SITE}/"
    linked = {home} | {to for source, to, _ in bench.links if source.startswith(home) and to.startswith(home)}
    return bench.web.files(SITE), sorted(linked), bench.sitemap_urls(SITE)


if __name__ == "__main__":
    owned, linked, sitemap = lists()
    print(len(owned), "page files,", len(linked), "linked URLs,", len(sitemap), "sitemap URLs")
    for name, urls in (("In the sitemap, not linked", only_in_first(sitemap, linked)),
                       ("Linked, not in the sitemap", only_in_first(linked, sitemap)),
                       ("In neither", in_neither(owned, linked, sitemap))):
        print(f"\n{name}:")
        for url in urls:
            print("  ", url)

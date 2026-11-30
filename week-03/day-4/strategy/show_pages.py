# Given - for each of your groups, shows which Quillfern pages appeared in search.

from pathlib import Path

from seolab import load_csv

if __name__ == "__main__":
    rows = load_csv(str(Path(__file__).resolve().parent / "clusters.csv"))
    if not rows or "group" not in rows[0]:
        raise SystemExit("Copy your finished clusters.csv from day 3 into this folder first.")
    group_of, found = {r["search"]: r["group"] for r in rows}, {}
    for row in load_csv("keywords/query_pages.csv"):
        pages = found.setdefault(group_of[row["query"]], {})
        pages[row["page"]] = pages.get(row["page"], 0) + int(row["impressions"])
    for group in sorted(set(group_of.values())):
        pages = found.get(group, {})
        total = sum(pages.values())
        print(group if pages else f"{group}   (no page was shown)")
        for page in sorted(pages, key=lambda p: -pages[p]):
            print(f"    {pages[page]:>6} impressions {pages[page] / total:>7.1%}  {page}")

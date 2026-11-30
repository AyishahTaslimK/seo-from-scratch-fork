# Given - compares each page's clicks before and after, with and without the season.

from seolab import load_csv


def clicks(period):
    return {r["page"]: int(r["clicks"]) for r in load_csv("gsc/pages.csv") if r["period"] == period}


if __name__ == "__main__":
    old_before, old_after = clicks("last_year_before"), clicks("last_year_after")
    before, after = clicks("before"), clicks("after")
    season = sum(old_after.values()) / sum(old_before.values())
    print("Last year:", sum(old_before.values()), "to", sum(old_after.values()), f"({season - 1:+.1%})")
    print("This year:", sum(before.values()), "to", sum(after.values()),
          f"({sum(after.values()) / sum(before.values()) - 1:+.1%})\n")
    print(f"{'page':50}{'before':>7}{'expected':>10}{'after':>7}")
    for page in sorted(before):
        expected = before[page] * season
        note = "fell" if after[page] < before[page] else "rose, within season" if after[page] <= expected else "rose"
        print(f"{page:50}{before[page]:>7}{expected:>10.0f}{after[page]:>7}  {note}")

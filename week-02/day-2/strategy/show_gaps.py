# Given - prints the totals of three tables that cover the same 28 days.

from seolab import load_csv


def total(rows, field):
    return sum(int(r[field]) for r in rows)


if __name__ == "__main__":
    daily = [r for r in load_csv("gsc/daily.csv") if "2026-10-26" <= r["date"] <= "2026-11-22"]
    queries = [r for r in load_csv("gsc/queries.csv") if r["period"] == "after"]
    pages = [r for r in load_csv("gsc/pages.csv") if r["period"] == "after"]
    print(f"{'':16}{'clicks':>9}{'impressions':>14}")
    for name, rows in (("property", daily), ("listed searches", queries), ("pages", pages)):
        print(f"{name:16}{total(rows, 'clicks'):>9}{total(rows, 'impressions'):>14}")

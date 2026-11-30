# Given - runs your totals.py on Quillfern's listed searches.

from totals import summary

from seolab import load_csv

if __name__ == "__main__":
    rows = load_csv("gsc/queries.csv")
    before = [r for r in rows if r["period"] == "before"]
    after = [r for r in rows if r["period"] == "after"]
    shared = {r["query"] for r in before} & {r["query"] for r in after}
    print("before", summary(before))
    print("after ", summary(after))
    print("after, only searches that were there before:")
    print("      ", summary([r for r in after if r["query"] in shared]))
    print("new searches:", sorted({r["query"] for r in after} - shared))

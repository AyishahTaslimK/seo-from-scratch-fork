# Given - prints clicks from listed searches, split three ways.

from seolab import load_csv

SPLITS = {
    "By brand": lambda r: brand(r),
    "By device": lambda r: r["device"].lower(),
    "By both": lambda r: f"{brand(r)} {r['device'].lower()}",
}


def brand(row):
    return "brand" if "quillfern" in row["query"].lower() else "non-brand"


def clicks(period, key):
    out = {}
    for row in load_csv("gsc/queries.csv"):
        if row["period"] == period:
            out[key(row)] = out.get(key(row), 0) + int(row["clicks"])
    return out


if __name__ == "__main__":
    for name, key in {"Total": lambda r: "all", **SPLITS}.items():
        before, after = clicks("before", key), clicks("after", key)
        print(name)
        for segment in sorted(before):
            change = (after[segment] - before[segment]) / before[segment]
            print(f"  {segment:20}{before[segment]:>7}{after[segment]:>7}{change:>+8.1%}")

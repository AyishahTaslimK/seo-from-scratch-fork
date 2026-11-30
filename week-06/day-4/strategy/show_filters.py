"""Given - show which plants match a choice of filters.

    python3 show_filters.py                               every recorded search
    python3 show_filters.py "light=low&price=under-20"    one choice
"""

import sys

from seolab import load_csv


def match(text):
    chosen = [part.split("=") for part in text.split("&")]
    return [p["name"] for p in load_csv("week6/plants.csv") if all(v in p[k].split() for k, v in chosen)]


if __name__ == "__main__":
    if len(sys.argv) > 1:
        rows = [{"filters": sys.argv[1], "search": "your choice", "low": "?", "high": "?"}]
    else:
        rows = load_csv("week6/filter_searches.csv")
    for row in rows:
        names = match(row["filters"])
        print(f"{row['filters']}   {row['search']}   {row['low']} to {row['high']} searches a month (invented)")
        print(f"    {len(names)} plants: {', '.join(names) or 'none'}")

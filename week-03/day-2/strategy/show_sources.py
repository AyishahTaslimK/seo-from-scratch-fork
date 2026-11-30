"""Given - find a keyword in all four sources, and in the seasons table.

    python3 show_sources.py pots          every row that contains the word or words
    python3 show_sources.py --seasons     interest by month, from 0 to 100
"""

import sys

from seolab import load_csv

COLUMNS = {"search_console": "query", "suggestions": "suggestion", "volumes": "keyword", "competitors": "keyword"}

if __name__ == "__main__":
    wanted = [w.lower() for w in sys.argv[1:]]
    if not wanted:
        print(__doc__)
    elif wanted == ["--seasons"]:
        for row in load_csv("keywords/seasons.csv"):
            print(f"{row['topic']:22}" + " ".join(f"{row[f'm{m:02d}']:>4}" for m in range(1, 13)))
    else:
        for name, column in COLUMNS.items():
            print(name)
            for row in load_csv(f"keywords/{name}.csv"):
                if all(w in row[column].lower() for w in wanted):
                    print("  ", row)

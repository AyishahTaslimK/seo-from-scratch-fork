"""Given - compare the text results of two recorded results pages.

    python3 compare_serps.py "buy monstera" "monstera plant for sale"
"""

import sys

from seolab import load_json

if __name__ == "__main__":
    serps = load_json("serps.json")
    if len(sys.argv) != 3 or any(s not in serps for s in sys.argv[1:]):
        sys.exit(__doc__ + "\nUse two searches from clusters.csv.")
    first, second = ({b["url"]: b["page"] for b in serps[s] if b["kind"] == "text"} for s in sys.argv[1:])
    print(f"{len(set(first) & set(second))} results in both:")
    for url in first:
        if url in second:
            print(f"  {first[url]:9} {url}")
    for name, mine, other in ((sys.argv[1], first, second), (sys.argv[2], second, first)):
        print(f"\nonly in {name!r}:")
        for url in mine:
            if url not in other:
                print(f"  {mine[url]:9} {url}")

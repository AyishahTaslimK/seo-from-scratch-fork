"""Print a recorded results page from top to bottom. The results pages are invented.

    python3 -m seolab.show_serp "monstera care"
    python3 -m seolab.show_serp                     list every recorded search
"""

import sys

from seolab import load_json


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    serps = load_json("serps.json")
    if not argv:
        print("\n".join(sorted(serps)))
        return 0
    if argv[0] not in serps:
        print(f"No recorded results page for {argv[0]!r}. Run this with no search to list them all.")
        return 1
    for place, block in enumerate(serps[argv[0]], start=1):
        detail = f"{block['url']}  ({block['page']})" if block["kind"] == "text" else ""
        print(f"{place:2}  {block['kind']:10} {detail}".rstrip())
    return 0


if __name__ == "__main__":
    sys.exit(main())

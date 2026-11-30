"""Given - show the invented language tags for a page in every market.

    python3 show_hreflang.py /plants/monstera
"""

import sys

from seolab import load_json

if __name__ == "__main__":
    ending = sys.argv[1] if len(sys.argv) > 1 else ""
    for url, page in load_json("week8/hreflang.json").items():
        if url.endswith(ending):
            print(f"{url}\n    canonical  {page['canonical']}")
            for code, target in page["alternates"]:
                print(f"    {code:10} {target}")

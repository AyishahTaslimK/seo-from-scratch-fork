"""Given - print a recorded page.

    python3 show_recording.py /plants                    every version
    python3 show_recording.py /plants raw                one version: raw, mobile or desktop
    python3 show_recording.py                            list the pages
"""

import sys

from seolab.recorded import PAGES, load

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in PAGES:
        sys.exit(__doc__ + "\n" + "\n".join(PAGES))
    for version in sys.argv[2:] or ("raw", "mobile", "desktop"):
        print(f"===== {version} =====")
        print(load(sys.argv[1], version))

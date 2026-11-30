"""Copy all of Quillfern's files (weeks 4 to 6) into a folder, so that you can edit them.

    python3 -m seolab.copy_site week-06/milestone/strategy/site

Writes FOLDER/quillfern.example/. Stops if that folder exists, so it never overwrites
your work. Use the copy with seolab.fakeweb.web2(FOLDER).
"""

import shutil
import sys
from pathlib import Path

from seolab.fakeweb import WEB_ROOT

SITE = "quillfern.example"


def copy_site(folder):
    target = Path(folder) / SITE
    if target.exists():
        raise FileExistsError(f"{target} already exists. Move or delete it first if you want a new copy.")
    for layer in (WEB_ROOT, WEB_ROOT.parent / "web2"):  # web2's files replace the older ones
        shutil.copytree(layer / SITE, target, dirs_exist_ok=True)
    return target


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        print("Copied to", copy_site(sys.argv[1]))
    except FileExistsError as error:
        sys.exit(str(error))

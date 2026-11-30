"""Pages recorded for week 7, each in three versions. All of them are invented.

    from seolab.recorded import PAGES, load
    load("/plants/monstera", "raw")

    raw       the HTML that the server sends to a phone, before any script runs
    mobile    the same page after a phone's browser has run its scripts
    desktop   the page after a desktop browser has run its scripts

Nobody clicked, typed or scrolled while these were recorded. On a real page, Search
Console's URL Inspection tool can show you the HTML that Google rendered.
"""

from seolab import DATA

FOLDER = DATA / "week7" / "recorded"
PAGES = ["/", "/delivery", "/guides/watering", "/plant-finder", "/plants", "/plants/monstera",
         "/plants/zz-plant", "/shops/leeds"]


def load(path, version):
    if path not in PAGES or version not in ("raw", "mobile", "desktop"):
        raise ValueError(f"No recording of {path!r} ({version!r})")
    name = path.strip("/").replace("/", "-") or "home"
    return (FOLDER / f"{name}.{version}.html").read_text(encoding="utf-8")

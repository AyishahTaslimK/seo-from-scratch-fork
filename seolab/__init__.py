"""The course's shared package: an offline web, a small search engine, and invented data.

Everything here is given. Nothing in it uses the network, and every business, page,
query count and click count in it is invented.

    from seolab import load_csv, load_json, read_table
"""

import csv
import json
import re
from pathlib import Path

DATA = Path(__file__).parent / "data"


def load_csv(name):
    """Rows of seolab/data/<name> (or of any CSV path) as dicts. Every value is text."""
    path = Path(name) if Path(name).is_absolute() else DATA / name
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_json(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def read_table(text):
    """The first Markdown table in text, as a list of dicts. [] if there is none."""
    rows = []
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            if rows:
                break
            continue
        rows.append([cell.strip().strip("`") for cell in line.strip().strip("|").split("|")])
    if len(rows) < 2:
        return []
    return [dict(zip(rows[0], row)) for row in rows[2:]]


def unwrap(text):
    """Join wrapped lines, so that a phrase can be found wherever its line ends.
    Tables, headings, code blocks, blank lines and the start of each list item stay as they are."""
    lines, in_code = [], False
    for line in text.split("\n"):
        fence = line.lstrip().startswith("```")
        starts = fence or in_code or not line.strip() or re.match(r"\s*([|#>]|[-*+]\s|\d+[.)]\s)", line)
        before = lines[-1].lstrip() if lines else ""
        if starts or not before or before.startswith(("|", "#", "```")):
            lines.append(line)
        else:
            lines[-1] = lines[-1].rstrip() + " " + line.strip()
        if fence:
            in_code = not in_code
    return "\n".join(lines)

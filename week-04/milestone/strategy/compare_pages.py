# Given - compares your five pages with the current ones.

import shutil
import tempfile
from pathlib import Path

from seolab import load_json
from seolab.bench import Bench
from seolab.check_page import unanswered
from seolab.fakeweb import web2

HERE = Path(__file__).resolve().parent
PAGES = {"/guides/watering": "watering.html", "/shops/leeds": "leeds.html", "/plants/aloe": "aloe.html",
         "/plants/easy": "easy.html", "/guides/pets": "pets.html"}


def compare():
    """{page: (answered before, answered after, position before, position after)}"""
    briefs, site = load_json("week4/briefs.json"), "https://quillfern.example"
    with tempfile.TemporaryDirectory() as tmp:
        for page, name in PAGES.items():
            target = Path(tmp) / "quillfern.example" / (page[1:] + ".html")
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(HERE / name, target)
        before, after = Bench(web2()), Bench(web2(tmp))
        result = {}
        for page in PAGES:
            questions, search = briefs[page]["questions"], briefs[page]["search"]
            answered = [len(questions) - len(unanswered(b.web.fetch(site + page).text, questions)) for b in (before, after)]
            result[page] = (*answered, *(b.position(search, site + page) or "none" for b in (before, after)))
    return result


if __name__ == "__main__":
    print(f"{'page':20}{'answered':>14}{'position':>16}")
    for page, (a, b, c, d) in compare().items():
        print(f"{page:20}{f'{a} to {b}':>14}{f'{c} to {d}':>16}")

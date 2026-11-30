"""Check a rewritten page against its brief and the fact sheets.

    python3 -m seolab.check_page /guides/watering week-04/day-3/strategy/watering.html

Given, for Strategists and for tests. Builders write their own versions of these checks
in week 4, so do not import this in a Builder lab.

It looks for numbers and words that no allowed fact contains. That is a prompt to look
again, not a verdict. A false sentence can use only true numbers, and this cannot tell.
"""

import re
import sys
from collections import Counter
from pathlib import Path

from bs4 import BeautifulSoup

from seolab import load_csv, load_json
from seolab.bench import words

FACTS = Path(__file__).parent / "facts"
WATCH = ("best", "cheapest", "clinically", "cure", "free", "guaranteed", "never", "proven", "safe")


def facts_for(path):
    """The text of every fact that this page may use."""
    facts = [r["fact"] for r in load_csv(str(FACTS / "business.csv")) if r["page"] in ("*", path)]
    if path == "/guides/pets":
        facts += [" ".join(r.values()) for r in load_csv(str(FACTS / "pet_safety.csv"))]
        facts.append("non-toxic does not mean safe to eat")
    return facts


def sentences(html):
    """Title, description, headings and main text, one sentence at a time."""
    soup = BeautifulSoup(html, "html.parser")
    parts = [soup.title.get_text(" ", strip=True)] if soup.title else []
    parts += [m.get("content", "") for m in soup.find_all("meta", attrs={"name": "description"})]
    parts += [i.get("alt", "") for i in soup.find_all("img")]
    for tag in (soup.find("main") or soup).find_all(["h1", "h2", "h3", "p", "li", "td", "th", "figcaption"]):
        parts.append(tag.get_text(" ", strip=True))
    return [s.strip() for part in parts for s in re.split(r"(?<=[.?!])\s+", part) if s.strip()]


def unanswered(html, questions):
    """The questions that no single sentence answers. A question is not an answer."""
    sets = [set(words(s)) for s in sentences(html) if not s.endswith("?")]
    return [q["ask"] for q in questions
            if not any(set(words(" ".join(option))) <= s for option in q["options"] for s in sets)]


def unsupported(html, facts):
    """Numbers and watched words on the page that are in none of its facts."""
    def tokens(text):
        found = set(re.findall(r"\d+(?:\.\d+)?", text.replace(",", "")))
        return found | {w for w in WATCH if re.search(rf"(?<![\w-]){w}(?![\w-])", text.lower())}

    known = set().union(*(tokens(f) for f in facts))
    return sorted(set().union(*(tokens(s) for s in sentences(html))) - known)


def pet_units(html):
    """Sentences, and list items joined to the heading, or to the line ending in a colon, above them."""
    units = sentences(html)
    for item in (BeautifulSoup(html, "html.parser").find("main") or BeautifulSoup(html, "html.parser")).find_all("li"):
        above = item.find_parent(["ul", "ol"])
        above = above and above.find_previous(["h1", "h2", "h3", "p"])
        if above and (above.name != "p" or above.get_text(strip=True).endswith(":")):
            intro = re.split(r"(?<=[.?!])\s+", above.get_text(" ", strip=True))[-1]
            units.append(f"{intro} {item.get_text(' ', strip=True)}")
    return units


def pet_errors(html):
    """Claims about a plant and pets that the pet-safety sheet does not support."""
    plants = load_csv(str(FACTS / "pet_safety.csv"))
    soup, errors = BeautifulSoup(html, "html.parser"), []
    main = soup.find("main") or soup
    for tag in main.find_all(["table", "div", "dl"]):   # sentences() does not read these reliably
        text = tag.get_text(" ", strip=True).lower()
        if "toxic" in text and any(p["quillfern_name"].lower() in text for p in plants):
            errors.append(f"put pet-safety facts in <p> or <li>, where they can be checked, not in <{tag.name}>")
    for sentence in pet_units(html):
        lower = sentence.lower()
        non_toxic = re.search(r"\bnon-?\s?toxic\b", lower)
        toxic = re.search(r"\b(toxic|poison\w*)\b", re.sub(r"\bnon-?\s?toxic\b", "", lower))
        safe = re.search(r"\b(safe|harmless|pet-friendly|cat-friendly|dog-friendly)\b", lower)
        named = [p for p in plants if p["quillfern_name"].lower() in lower]
        if not (non_toxic or toxic or safe):
            continue
        if not named:
            # "It is safe for cats" names no plant, but readers will think of one. A question or a "not" is fine.
            if safe and re.search(r"\b(cats?|dogs?|pets?)\b|-friendly", lower) and not sentence.endswith("?") \
                    and not re.search(r"\b(not|never|no)\b|n['’]t\b", lower):
                errors.append(f"says more than any source does: {sentence!r}")
            continue
        if safe:
            errors.append(f"says more than the source does: {sentence!r}")
        elif non_toxic and toxic:
            errors.append(f"mixes toxic and non-toxic, so write two sentences: {sentence!r}")
        else:
            says = "non-toxic" if non_toxic else "toxic"
            wrong = [p["quillfern_name"] for p in named if p["cats"] != says or p["dogs"] != says]
            if wrong:
                errors.append(f"the sheet does not say {says} for {', '.join(wrong)}: {sentence!r}")
    return errors


def repeats(html, times=5, share=0.15):
    """Groups of three words that are repeated, and that fill much of the main text.

    A prompt to look for keyword stuffing. It needs both tests: a long, useful page may
    often say "cats and dogs", and a short one may say its subject three times.
    """
    soup = BeautifulSoup(html, "html.parser")
    tokens = re.findall(r"[a-z0-9']+", (soup.find("main") or soup).get_text(" ").lower())
    groups = Counter(zip(tokens, tokens[1:], tokens[2:]))
    return sorted(" ".join(group) for group, count in groups.items()
                  if count >= times and 3 * count / len(tokens) >= share)


def problems(path, html):
    """Every problem, as a list of text. An empty list means that the checks found nothing."""
    brief = load_json("week4/briefs.json").get(path, {"questions": []})
    found = [f"not answered in one sentence: {ask}" for ask in unanswered(html, brief["questions"])]
    found += [f"in no fact for this page: {token}" for token in unsupported(html, facts_for(path))]
    found += pet_errors(html)
    return found


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2:
        print("usage: python3 -m seolab.check_page /guides/watering FILE.html")
        return 2
    found = problems(argv[0], Path(argv[1]).read_text(encoding="utf-8"))
    print("\n".join(found) or "Nothing found. Now read it aloud: these checks cannot judge the writing.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())

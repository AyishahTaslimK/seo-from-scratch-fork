"""Check a page you marked up against the facts in seolab/data/week8/facts.json.

    python3 -m seolab.markup_check /plants/monstera week-08/day-1/strategy/monstera.html

Given, for Strategists and for tests. Builders write their own checks in week 8, so do
not import this in a Builder lab. It covers what this week teaches. On a real page, also
use Google's Rich Results Test. Passing a test never guarantees a rich result.
"""

import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

from seolab import load_json
from seolab.check_page import pet_errors

SITE = "https://quillfern.example"


def read_nodes(soup):
    """{type: node} for the page's JSON-LD. Raises ValueError for invalid JSON or a repeated type."""
    nodes = {}
    for tag in soup.find_all("script", type="application/ld+json"):
        data = json.loads(tag.get_text())
        for node in data if isinstance(data, list) else data.get("@graph", [data]):
            kind = node.get("@type")
            if not isinstance(kind, str) or kind in nodes:
                raise ValueError("give each item one @type, and use each type once")
            if "schema.org" not in str(node.get("@context", data.get("@context", "") if isinstance(data, dict) else "")):
                raise ValueError(f'{kind} needs "@context": "https://schema.org"')
            nodes[kind] = node
    return nodes


def check_product(node, facts):
    offer = node.get("offers") if isinstance(node.get("offers"), dict) else {}
    want = {"name": (node.get("name"), facts["name"]), "image": (node.get("image"), facts["image"]),
            "price": (str(offer.get("price")), str(facts["price"])),
            "priceCurrency": (offer.get("priceCurrency"), "GBP"),
            "availability": (str(offer.get("availability")).rsplit("/", 1)[-1], facts["availability"])}
    if offer.get("@type") != "Offer":
        yield "offers needs the type Offer"
    for field, (got, right) in want.items():
        if got != right:
            yield f"Product: {field} is {got!r}, and the fact is {right!r}"


def check_crumbs(node, path, facts):
    want = [("Home", SITE + "/"), (facts["parent"][0], SITE + facts["parent"][1]), (facts["name"], SITE + path)]
    items = node.get("itemListElement", [])
    if [i.get("position") for i in items] != [1, 2, 3] or any(i.get("@type") != "ListItem" for i in items):
        yield "BreadcrumbList needs three ListItems, at positions 1, 2 and 3"
        return
    for item, (name, url) in zip(items, want):
        if item.get("name") != name or item.get("item", url if item is items[-1] else None) != url:
            yield f"breadcrumb step {item['position']} should be {name!r}, with the URL {url}"


def check_shop(node, facts):
    address = node.get("address") if isinstance(node.get("address"), dict) else {}
    hours = node.get("openingHoursSpecification") or {}
    hours = hours[0] if isinstance(hours, list) and len(hours) == 1 else hours
    hours = hours if isinstance(hours, dict) else {}
    days = hours.get("dayOfWeek") or []
    days = sorted(str(d).rsplit("/", 1)[-1] for d in (days if isinstance(days, list) else [days]))
    want = {"name": (node.get("name"), facts["name"]), "street": (address.get("streetAddress"), facts["street"]),
            "city": (address.get("addressLocality"), facts["city"]), "country": (address.get("addressCountry"), "GB"),
            "telephone": (re.sub(r"[^\d+]", "", str(node.get("telephone"))), facts["phone"]),
            "days": (days, sorted(facts["days"])), "opens": (hours.get("opens"), facts["opens"]),
            "closes": (hours.get("closes"), facts["closes"])}
    if address.get("@type") != "PostalAddress":
        yield "address needs the type PostalAddress"
    for field, (got, right) in want.items():
        if got != right:
            yield f"Store: {field} is {got!r}, and the fact is {right!r}"


def problems(path, html):
    facts = load_json("week8/facts.json")[path]
    soup = BeautifulSoup(html, "html.parser")
    text = (soup.find("main") or soup).get_text(" ", strip=True)
    try:
        nodes = read_nodes(soup)
    except (ValueError, AttributeError) as error:
        return [f"the JSON-LD cannot be used: {error}"]
    wanted = {"Product", "BreadcrumbList"} if facts["kind"] == "product" else {"Store"}
    found = [f"use exactly these types: {sorted(wanted)}"] if set(nodes) != wanted else []
    if facts["kind"] == "product":
        found += check_product(nodes.get("Product", {}), facts)
        found += check_crumbs(nodes.get("BreadcrumbList", {}), path, facts)
        if not re.search(rf"£{facts['price']}(?![\d.,]*\d)", text):
            found.append(f"the page does not show £{facts['price']}")
        shown = [a.get_text(strip=True) for a in soup.find_all("a", href=facts["parent"][1])]
        if facts["parent"][0] not in shown:
            found.append(f"the page needs a visible link to {facts['parent'][0]}, like its breadcrumb")
        if not any(img.get("src") in (facts["image"], facts["image"].replace(SITE, "")) for img in soup.find_all("img")):
            found.append("the page does not show the image that its markup names")
    else:
        found += check_shop(nodes.get("Store", {}), facts)
        digits = re.sub(r"\D", "", text)
        if facts["phone"][3:] not in digits:
            found.append("the page does not show the phone number")
        found += [f"the page does not say {part!r}" for part in (facts["street"], facts["city"], *facts["visible"])
                  if part.lower() not in text.lower()]
    if facts["name"].lower() not in text.lower():
        found.append(f"the page does not say {facts['name']!r}")
    if any("aggregateRating" in n or "review" in n for n in nodes.values()):
        found.append("no fact supports a rating or a review")
    return found + pet_errors(html)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2 or argv[0] not in load_json("week8/facts.json"):
        print(__doc__)
        return 2
    found = problems(argv[0], Path(argv[1]).read_text(encoding="utf-8"))
    print("\n".join(found) or "Nothing found. This does not guarantee a rich result.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())

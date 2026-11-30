import json

import pytest

from seolab.markup_check import problems

SITE = "https://quillfern.example"
BODY = '<a href="/plants">Plants</a><main><h1>Monstera</h1><img src="/images/monstera.jpg"><p>Only £42.</p></main>'


def page(body=BODY, **changes):
    product = {"@context": "https://schema.org", "@type": "Product", "name": "Monstera",
               "image": SITE + "/images/monstera.jpg",
               "offers": {"@type": "Offer", "price": 42, "priceCurrency": "GBP",
                          "availability": "https://schema.org/InStock"}, **changes}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n, "name": name, "item": SITE + path}
        for n, (name, path) in enumerate([("Home", "/"), ("Plants", "/plants"), ("Monstera", "/plants/monstera")], 1)]}
    return f'<script type="application/ld+json">{json.dumps([product, crumbs])}</script>{body}'


def test_a_correct_page():
    assert problems("/plants/monstera", page()) == []


@pytest.mark.parametrize("html", [
    page(body=BODY.replace("£42", "£420")),
    page(body=BODY.replace("£42", "£42.50")),
    page(name="Best monstera"),
    page(aggregateRating={"ratingValue": 5}),
    page(offers={"@type": "Offer", "price": 19, "priceCurrency": "GBP", "availability": "InStock"}),
    page(body=BODY.replace("/images/monstera.jpg", "/images/other.jpg")),
    page(body=BODY.replace("Only", "Non-toxic monstera, only")),
    '<script type="application/ld+json">{bad,}</script>' + BODY,
    '<script type="application/ld+json">"text"</script>' + BODY,
    BODY,
])
def test_problems_are_found(html):
    assert problems("/plants/monstera", html)

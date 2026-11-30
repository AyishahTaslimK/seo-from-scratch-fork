# Day 2 — From on sale to gone

> **By the end of today** you can check that a product's page, markup and status match
> its stock (B), or plan what happens to a product page from launch to removal (S).

---

## Read first

- [ ] Google — [Merchant listing markup](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing): `availability` · 5 min
- [ ] Google — [Product variant markup](https://developers.google.com/search/docs/appearance/structured-data/product-variants) · 12 min
- [ ] Google — [Troubleshoot crawling errors](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors): soft 404s, again from week 5 · 5 min

---

## What you need to know

### Draw this first

Draw a product's life as a line: on sale, out of stock, back again, replaced and gone.
Above each point, write what a visitor should see. Below it, write the status.

### Ask what will happen next

| State | Status | People see | Markup says |
|---|---|---|---|
| In stock | 200 | price and how to buy | `InStock` |
| Back soon | 200 | "out of stock", and when it returns, if known | `OutOfStock` |
| Replaced | 301 | the replacement | the new page's own |
| Gone | 404 or 410 | a helpful message | none |

This is the course's plan for a shop, and it uses Google's advice on removed pages from
week 5. It is not a Google rule for every product. **Out of stock does not mean gone.** If
you remove the page, people who come looking cannot find out when the plant will return.
Only redirect to a real replacement.

### Variants

If people choose between sizes or colours of one product, one page may be enough. Google's
`ProductGroup` markup links them. Give the group an ID. Give each variant its own ID, such
as an SKU, and a URL that opens with that variant chosen. Google's rules differ a little
between a single page and several pages, so read its guide. Our check covers only part of
it.

### Today's finding

**Five of the ten products have a page, markup or status that does not match the owner's
stock list.** Two have the wrong stock in their markup. One went back to the home page
and not to its replacement, and one that has gone still returns 200. **The calathea will
be back, but its page is already a 404.**

Our check looks for the words "out of stock". It would miss "sold out", so a person still
has to read the page.

---

## Exercises

**Builders**: write `stockstate.py`.

```bash
pytest week-08/day-2/build -v
```

**Strategists**: run `show_stock.py`, then write `LIFECYCLE.md`.

```bash
cd week-08/day-2/strategy && python3 show_stock.py
```

Then, from the course folder:

```bash
pytest week-08/day-2/strategy -v
```

**Together, in the live hour:** the Strategist plays the shop owner and knows what will
happen to the product. The Builder may ask three questions before choosing a status.

---

## Predict-then-run

A plant is out of stock for six months and will then return. Choose its status, what
visitors should see and what the markup should say. Then look for one like it in
`show_stock.py`, or in `stock.csv` and `responses.json`.

---

## Before you close the laptop

Commit, push, fill in the signal log.

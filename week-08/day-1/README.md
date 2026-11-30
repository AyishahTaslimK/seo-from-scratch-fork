# Day 1 — Complete is not the same as true

> **By the end of today** you can check product and breadcrumb markup against Google's
> fields and against the page (B), or write it for two pages (S).

---

## Read first

- [ ] Google — [Introduction to structured data](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) · 8 min
- [ ] Google — [General structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) · 8 min
- [ ] Google — [Merchant listing markup](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing): required properties · 10 min
- [ ] Google — [Breadcrumb markup](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb): required properties · 5 min
- [ ] Google — [Review snippet guidelines](https://developers.google.com/search/docs/appearance/structured-data/review-snippet): self-serving reviews · 5 min

---

## What you need to know

### Draw this first

Draw a product page with its name, price, photo and stock. Next to it, write the same
four facts as markup, and draw a line between each pair. Which line is missing?

### What Google asks for

We checked these fields on 30 November 2026. **Check them again before you use them.**

| Markup | Required |
|---|---|
| **Merchant listing**: a page where people can buy the product | `name`, `image`, and an offer with a price above zero and its currency |
| **Product snippet** | `name`, and a review, a rating or an offer |
| **Breadcrumb** | at least two steps, each with a `position`, a `name` and a URL. The last URL is optional |

Extra fields can be useful too. Stock (`availability`) is recommended for merchant
listings, so our pages include it. Google also accepts other ways to write a price, but
this course only uses `offers.price`.

### The page comes first

Google says not to mark up anything that people cannot see. Markup can also make a page
**eligible** for a rich result, but it does not guarantee one.

### Features come and go

**Google stopped showing the FAQ rich result on 7 May 2026.** It has since removed the
guide, and the old address now leads to its
[update log](https://developers.google.com/search/updates). Many older articles still
recommend that markup. Questions and answers can still help readers. They just do not get
that rich result.

### Today's finding

**The snake plant's Product markup has every required field. It says £19, and the page
says £24.** Only comparing the two finds that mistake.

Two ratings also have different problems. Visitors cannot see the aloe's 4.9. They can
see the Leeds shop's 4.8, but it is the shop's rating on its own site. Google does not
show stars for that.

---

## Exercises

**Builders**: write `richdata.py`.

```bash
pytest week-08/day-1/build -v
```

**Strategists**: add markup to `monstera.html` and `terracotta.html`, then write
`MARKUP_NOTES.md`.

```bash
python3 -m seolab.markup_check /plants/monstera week-08/day-1/strategy/monstera.html
pytest week-08/day-1/strategy -v
```

On a real page, also use Google's
[Rich Results Test](https://search.google.com/test/rich-results) and the
[Schema Markup Validator](https://validator.schema.org/). They answer different questions.
Neither of them tells you that your price is true.

**Together, in the live hour:** the Strategist changes one value in their markup without
saying which. The Builder looks for it with the required-field checks, then with the
page checks. Which ones found it?

---

## Predict-then-run

A product's markup has a `name`, `image`, `price` and `priceCurrency`. How many of those
four could still be wrong? How would you check each one?

---

## Before you close the laptop

Commit, push, fill in the signal log.

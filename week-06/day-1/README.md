# Day 1 — How many clicks away?

> **By the end of today** you can find deep, orphaned and unreachable pages (B), or
> redraw a site so that each useful page is near the home page (S).

---

## Read first

- [ ] Google — [Help Google understand your ecommerce site structure](https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure) · 6 min
- [ ] Google — [SEO link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable): internal links · 5 min

---

## What you need to know

### Draw this first

Draw the home page at the top. Put every page that it links to below it, then every page
that those link to. The rows show the number of clicks. Where is the lanternleaf?

### Three kinds of hard-to-reach page

| Kind | What it means |
|---|---|
| **Deep** | it takes many clicks to reach. There is no official limit, and ours of two is a course choice |
| **Orphan** | no other page on the site links to it |
| **Unreachable** | no chain of clicks from the home page leads to it. Every orphan is unreachable, except the home page itself. So are pages that only link to each other |

Google says that it can use the number of links to a page, and the number needed to reach
it, to estimate how important that page is compared with others on the site. It also says
that every page you care about should have a link from at least one other page. It gives
no ideal number of clicks or links.

### A useful link helps the reader

A **hub** is a page that introduces a group of pages and links to them, such as `/plants`.
**Breadcrumbs** show where a page is in the site, such as Home > Plants > Monstera. Both
help people find their way. Week 8 covers the markup for breadcrumbs.

Do not put everything in the menu. It would be hard to use, and you would lose the chance
to show what matters most.

### Today's finding

**Five pages are more than two clicks from the home page. The lanternleaf and the moss
pole are four clicks away,** behind two "More plants" links.

Three pages cannot be reached by clicking. `/guides/humidity` needs a link.
`/plants/monstera-xl` and `/plants/pothos-set` should become redirects, so they do not.
**Not every orphan needs a link.** Pages that return an error, or that nothing finds,
are not in this graph. Use your week 5 report to find those.

---

## Exercises

**Builders**: write `depth.py`.

```bash
pytest week-06/day-1/build -v
```

**Strategists**: read `seolab/data/week6/structure.csv`, then fill in `SITE_TREE.md`.

```bash
pytest week-06/day-1/strategy -v
```

**Together, in the live hour:** the Strategist suggests one link. Before adding it, the
Builder works out which pages it would bring closer. Would a reader want that link?

---

## Predict-then-run

You add one link from `/plants` to `/plants/page-3`. How many clicks away will the
lanternleaf be? Write down your answer, then count the steps on your drawing.

---

## Before you close the laptop

Start your Project 1 copy, and record your first prediction in `CHANGES.csv`. Commit,
push, fill in the signal log.

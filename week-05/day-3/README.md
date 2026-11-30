# Day 3 — Which page should be shown?

> **By the end of today** you can check whether a page's canonical names a page that can
> be shown (B), or match four requests to four controls and their costs (S).

---

## Read first

- [ ] Google — [How to specify a canonical URL](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) · 12 min
- [ ] Google — [Fix canonicalization issues](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting) · 5 min
- [ ] Google — [Control how your content is used for generative AI](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) · 10 min
- [ ] Google — [Robots meta tag](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag): `nosnippet` and `data-nosnippet` · 6 min
- [ ] Google — [Pagination and incremental loading](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading): canonicals · 4 min

---

## What you need to know

### Draw this first

Draw a box for each page, and an arrow from each page to its canonical. Circle the pages
that can be shown. Which arrows lead to a page with no circle?

### Signals, not commands

| Signal | Google says |
|---|---|
| Redirect | strong |
| `rel="canonical"` | strong |
| In the sitemap | weak |

They work best when they agree. Google can still choose a different URL. Use full URLs in
canonicals, and do not use `noindex` to choose between copies on one site.

### A canonical needs a page that can be shown

The page it names should be the same or very similar, and should return 200. It should
not redirect, have a `noindex`, be blocked, or name yet another page as its canonical.
Page 2 of a list is not a copy of page 1, so **each page should be its own canonical**.

### Four controls that sound alike

| Control | What it covers | Where |
|---|---|---|
| **Search generative AI control** | AI features in Google Search, such as AI Overviews and AI Mode, and in Discover. Not model training | Search Console |
| **`Google-Extended`** | training and sources for certain other Google AI products, such as the Gemini app. It is not a Search ranking signal | robots.txt |
| **`nosnippet`**, **`data-nosnippet`** | text in snippets, including AI Overviews and AI Mode. `data-nosnippet` works only on a `span`, `div` or `section` | HTML. `nosnippet` can also be in a header |
| **`noindex`** | the whole page, out of Search | a meta tag or header |

Each control has a cost, and none of them makes a page private. These controls are for
Google. *AEO From Scratch* covers other companies' crawlers.

### Today's finding

**Ten pages name another URL as their canonical. Eight of them are wrong.** Only
`/plants?sort=price` and `/plants?sort=name` are real copies of the page they name. The
worst is `/plants/monstera-large`. It names a page with a `noindex`, so neither page may
appear.

Our check compares the pages' main headings, so "may be a different page" is only a
hint. Two pages can have different headings and still be copies.

---

## Exercises

**Builders**: copy `directives.py`, then write `canonicals.py`.

```bash
pytest week-05/day-3/build -v
```

**Strategists**: fill in `CONTROLS.md`.

```bash
pytest week-05/day-3/strategy -v
```

**Together, in the live hour:** the Builder draws the arrows for the three monstera pages
and the three pothos pages. For each group, the Strategist decides which pages should
exist. Only then choose the canonicals and redirects.

---

## Predict-then-run

`/plants/pothos-pair` names `/plants/pothos-set`, and that names `/plants/golden-pothos`.
Are all three the same product? Write down what `problem` will say for the first two.

---

## Before you close the laptop

Commit, push, fill in the signal log.

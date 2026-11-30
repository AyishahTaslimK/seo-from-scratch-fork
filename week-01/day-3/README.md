# Day 3 — Indexed, then ranked

> **By the end of today** you can turn the evidence about a page into one stage and one
> reason (B), or explain five bench positions by the rules behind them (S).

---

## Read first

- [ ] Google — [A guide to Google Search ranking systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide): link analysis, and site diversity · 8 min
- [ ] Google — [Our principles for ranking results](https://developers.google.com/search/docs/ranking/principles-for-ranking-results) · 8 min. This is Google's account of itself: good evidence of what Google says it does, but not an independent check
- [ ] The rules at the top of `seolab/bench.py` · 10 min

---

## What you need to know

### Draw this first

Draw two boxes, *read* and *indexed*. Between them, draw three ways for a page to be left
out: the page asks to be left out (`noindex`), another URL stands for it (duplicate or
canonical), or it has too little content.

### Read does not mean indexed

Google does not promise to index every page it reads. The bench is stricter and simpler
than Google. It always obeys a canonical, which Google treats as a strong signal that it
can ignore. It also drops any page with fewer than 12 words, and that number is invented.

### Today's finding

**Of Quillfern's 37 pages, 6 are lost at crawl and 5 at index. Only 26 can rank at all.**
Work on titles and content would do nothing for the other 11 yet.

### What the bench scores

For each query word, the bench looks at the title (R1), headings (R2), main text (R3) and
the text of links to the page (R4). Rare words count for more. It then multiplies the
total by a number based on the page's PageRank (R5), and normally shows at most two pages
from one site (R6).

That last rule explains a result that looks odd. For `easy houseplants for beginners`,
`/blog/best-easy-plants` would be seventh, but two other Quillfern pages already hold the
site's two places. Three of its pages are competing for the same search.

### A bench position is not a Google position

The bench explains *why this page, under these rules*. Google uses many more signals,
including the searcher's location, language and device. Never use a bench position to
predict a real one.

---

## Exercises

**Builders**: write `explain.py`.

```bash
pytest week-01/day-3/build -v
```

**Strategists**: fill in `RANKING.md`.

```bash
pytest week-01/day-3/strategy -v
```

**Together, in the live hour:** the Strategist picks one result and hides its scores. The
Builder predicts which rule gave it the most points, then they check. Swap roles.

---

## Predict-then-run

`/shops/leeds` is titled "Store 2". Before you search the bench for `plant shop leeds`,
write down whether that page will be in the top 10, and which rules could put it there.

---

## Before you close the laptop

Commit, push, fill in the signal log.

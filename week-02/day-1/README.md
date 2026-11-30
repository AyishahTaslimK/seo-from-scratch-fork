# Day 1 — One average, three stories

> **By the end of today** you can work out clicks, impressions, CTR and position from
> rows, and explain how a correct average can still mislead.

---

## Read first

- [ ] Search Console Help — [Performance report](https://support.google.com/webmasters/answer/7576553): the metrics · 10 min
- [ ] Search Console Help — [What are impressions, position and clicks?](https://support.google.com/webmasters/answer/7042828): average position · 10 min

---

## What you need to know

### Draw this first

Draw one block for each search. Make its width its impressions, and write its position
inside. The average position has to count the *whole width*, not the number of blocks.

### Four numbers

| | What it counts |
|---|---|
| **Impressions** | Times that a link to your site was shown in search results |
| **Clicks** | Clicks from those results to your site |
| **CTR** | Clicks divided by impressions. Work it out from totals; do not average the rows |
| **Position** | Where your topmost link was. 1 is the top, so a **smaller** number is better |

### Work it out by hand

A search with 90 impressions is at position 2, and one with 10 is at position 12:

    (2 x 90 + 12 x 10) / 100 = 3

The plain average is (2 + 12) / 2 = 7. It treats the small search as if it were just as
common as the big one.

### Today's finding

| How position is worked out | Before | After | Looks |
|---|---|---|---|
| Every row counted once (wrong) | 7.48 | 7.03 | a little better |
| Weighted by impressions | 7.90 | 14.82 | much worse |
| Weighted, same searches only | 7.90 | 6.25 | better |

**The weighted number is right, and it still misleads.** Quillfern newly appears for
`houseplants`, a very common search, at about position 34. That changed which searches
are in the average. On average, the searches it already appeared for moved up.

---

## Exercises

**Builders**: write `gsc.py`.

```bash
pytest week-02/day-1/build -v
```

**Strategists**: write `totals.py`, then run `show_totals.py`.

```bash
pytest week-02/day-1/strategy -v
cd week-02/day-1/strategy && python3 show_totals.py
```

**Together, in the live hour:** the Builder shows the three pairs of numbers without
saying how each was worked out. The Strategist writes a headline for each one. Then
decide which headlines the data supports.

---

## Predict-then-run

A shop starts to appear for a huge new search, at position 60. Nothing else changes.
Before you run anything, write down what happens to its clicks, CTR and average position.

---

## Before you close the laptop

Commit, push, fill in the signal log.

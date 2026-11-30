# Day 3 — What the total hid

> **By the end of today** you can split clicks by brand, device and country, and find a
> fall that each split on its own hides.

---

## Read first

- [ ] Google — [Debugging drops in Google Search traffic](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops): how to look at the pattern of a drop · 12 min
- [ ] Google — [Improving SEO with a Search Console bubble chart](https://developers.google.com/search/docs/monitor-debug/bubble-chart-analysis) · 10 min

---

## What you need to know

### Draw this first

Draw a two-by-two grid. Brand and non-brand go down the side, mobile and desktop go
across the top. Today's numbers go in the four boxes, and their totals go around the edge.

### Brand and non-brand

A **brand** search contains the business's name. The person already knows the shop. A
**non-brand** search, such as `low light houseplants`, might come from someone who has
never heard of it. A radio mention can raise brand clicks without any change to the site.

Write down exactly what counts as brand, including misspellings, and use the same rule
every month.

### Today's finding

**Clicks from listed searches rose by brand, by non-brand, on phones, on computers and in
both countries. But non-brand clicks on phones fell 18.9%, from 1,509 to 1,224.** Brand
searches hid it in the phone total. Desktop searches hid it in the non-brand total. You
can only see it in one box of your grid.

### Don't look until you find something

With enough splits, some small segment will always seem to fall. Choose your splits
before you look, with a reason for each. Ignore a segment with only a few clicks.

---

## Exercises

**Builders**: write `segment.py`. It takes a function that returns each row's segment, so
that you can split the rows any way you like.

```bash
pytest week-02/day-3/build -v
```

**Strategists**: run `show_segments.py`, then write `SEGMENTS.md`.

```bash
cd week-02/day-3/strategy && python3 show_segments.py
```

Then, from the course folder:

```bash
pytest week-02/day-3/strategy -v
```

**Together, in the live hour:** the Strategist chooses two more splits and gives a reason
for each **before** seeing any results. The Builder runs them. Decide together whether
any result is worth reporting.

---

## Predict-then-run

Cover the finding. If mobile clicks rose and non-brand clicks rose, can non-brand mobile
clicks have fallen? Make up four numbers for the boxes that show your answer.

---

## Before you close the laptop

Commit, push, fill in the signal log.

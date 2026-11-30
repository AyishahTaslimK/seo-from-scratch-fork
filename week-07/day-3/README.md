# Day 3 — Who is the average hiding?

> **By the end of today** you can judge a template's Core Web Vitals from real visits, for
> phones and computers separately, and explain what an average hides.

---

## Read first

- [ ] web.dev — [Web Vitals](https://web.dev/articles/vitals) · 10 min
- [ ] web.dev — [How the Core Web Vitals thresholds were defined](https://web.dev/articles/defining-core-web-vitals-thresholds): the first part · 8 min
- [ ] Google — [Understanding page experience](https://developers.google.com/search/docs/appearance/page-experience) · 5 min

---

## What you need to know

### Draw this first

Draw eight dots in a line, from the fastest visit to the slowest, and circle the 6th. Then
mark roughly where the average would be. Who is to the right of it?

### Three questions for every page

| Metric | What it asks | Good | Poor |
|---|---|---|---|
| **LCP** | How soon does the largest thing on the screen appear? | 2.5 s or less | over 4 s |
| **INP** | How quickly does the page respond to taps and typing? | 200 ms or less | over 500 ms |
| **CLS** | How much does the page move unexpectedly? | 0.1 or less | over 0.25 |

Anything in between **needs improvement**. CLS is a score and has no unit.

### The 75th percentile

A group passes if **all three** metrics are good at the 75th percentile (p75). That
means at least three in four visits are that good or better. Always keep phones and
computers apart.

Our method sorts the values and takes the one at place `ceil(0.75 x n)`. For eight values,
that is the 6th. Some tools work it out in other ways, so their results can differ a
little.

### Today's finding

| Product pages on phones | LCP | Rating |
|---|---|---|
| Average | 2,420 ms | looks good |
| **75th percentile** | **3,904 ms** | **needs improvement** |

**The average passes, but about a third of those loads are very slow.** Three other groups
also fail. Category pages on phones fail INP (340 ms). Guides fail CLS on phones (0.206)
and on computers (0.164). The gift page has only 14 loads, so we do not judge it. Our
minimum is 75, which is a course choice. Google's tools have rules of their own.

### What this means for rankings

Google says that its ranking systems use Core Web Vitals. It also says that there is no
single page experience signal, and that good results do not guarantee a place at the top.
Fix slow pages for the people who use them.

---

## Exercises

**Builders**: write `vitals.py`.

```bash
pytest week-07/day-3/build -v
```

**Strategists**: work out one p75 by hand, read `seolab/data/week7/summary.csv`, then
write `VERDICTS.md`.

```bash
pytest week-07/day-3/strategy -v
```

**Together, in the live hour:** the Builder reads out the product page's average. The
Strategist decides whether to act on it. Then show the p75, and let them decide again.

---

## Predict-then-run

In 100 visits, 70 take 1 second and 30 take 5 seconds. Work out the average and the p75.
Which one would you show the owner?

---

## Before you close the laptop

Commit, push, fill in the signal log.

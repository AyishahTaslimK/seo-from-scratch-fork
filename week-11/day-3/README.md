# Day 3 — Split pages, and choose the rule first

> **By the end of today** you can match pages, and let chance choose the groups (B), or
> write a full test plan before any results exist (S).

---

## Read first

- [ ] Google — [Minimize A/B testing impact in Google Search](https://developers.google.com/search/docs/crawling-indexing/website-testing) · 10 min
- [ ] SearchPilot — [What is SEO testing?](https://www.searchpilot.com/resources/blog/what-is-seo-split-testing): why pages are split, and how the groups are chosen · 15 min. **SearchPilot sells SEO tests.** Read it for the method, not its results or claims about its product

---

## What you need to know

### Draw this first

Draw six pages: two large, two medium and two small. Put three in each group by tossing a
coin. Could one group get both large pages? Now make three pairs of similar pages, and
toss a coin inside each pair.

### Why pages?

A normal website test shows different versions to different **people**. In Search,
Google needs one version of each page, and we cannot choose who sees which title in the
results. So we change some **pages** and leave similar ones alone.

| Step | Why |
|---|---|
| Leave out small pages, and any with another change planned | small pages mostly add chance, and another change would be mixed with ours |
| Pair pages with the same template and similar clicks | then the groups start out alike |
| Choose one of each pair **at random** | nobody can choose the pages that they expect to do well |
| Write down the seed, and use it once | trying seeds until you like the groups is also choosing |

### The plan comes before the result

It needs the change, the unit, the pages, the main measure, the dates, the smallest
effect worth shipping, and the rule for **ship, stop or run again**. Give it a date that
is before the start of the test.

### Keep tests safe for Search

Show people and Googlebot the same page. **Don't cloak.** If a test has extra URLs, Google
recommends `rel="canonical"` instead of `noindex`. If it redirects people, use a 302, not
a 301. Run a test only as long as you need, then remove anything used only for the test.
Our test changes titles on the same URLs, so it needs no extra URLs or redirects.

### Today's finding

Mossgate has 80 pages, and 70 can be in the test. They make 35 pairs. We made the groups
1,000 times each way, and looked at how far apart their clicks were **before** the test:

| How we make the groups | 95% of the time, their clicks differ by at most |
|---|---|
| At random, without pairs | **91.9%** |
| At random, inside each pair | **16.4%** |

A few large pages can change a whole group. Pairs share them out more evenly. They do not
make the groups the same, so day 4 compares the **changes** inside each pair.

---

## Exercises

**Builders**: write `split.py`.

```bash
pytest week-11/day-3/build -v
```

**Strategists**: use `pages.csv` and `plan.json`, in `seolab/data/week11/`. Then write
`TEST_PLAN.md`. **Do not open the results.**

```bash
pytest week-11/day-3/strategy -v
```

**Together, in the live hour:** read each other's decision rules, and make up a result
that a rule does not cover. Then fix the rule.

---

## Predict-then-run

One page gets half of all the clicks. Will pairs fix that? What could you do before the
test starts? Write your answer, then change one page in a copy of the data and try it.

---

## Before you close the laptop

Commit, push, fill in the signal log.

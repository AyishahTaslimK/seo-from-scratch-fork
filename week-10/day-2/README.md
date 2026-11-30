# Day 2 — Sometimes the right answer is "do nothing"

> **By the end of today** you can sort real Googlebot requests by kind (B), or decide
> whether five sites need to think about crawl budget (S).

---

## Read first

- [ ] Google — [Optimize your crawl budget](https://developers.google.com/crawling/docs/crawl-budget): who it is for, and the best practices · 20 min
- [ ] Search Console Help — [Crawl Stats report](https://support.google.com/webmasters/answer/9679690): who it is for · 5 min

---

## What you need to know

### Draw this first

Draw a tap, a hose and a bucket. The tap is how much Google can crawl without overloading
your server. The bucket is how much it wants to crawl. Which of them limits a site with
64 pages that rarely change?

### Who needs the guide

Google says that you don't need its guide if your site has no large number of fast-changing
pages, or if your pages seem to be crawled **on the day they are published**. Its guide is
mainly for:

| Site | Google's rough estimate |
|---|---|
| Very large | 1 million pages or more that change about once a week |
| Medium or large | 10,000 pages or more that change every day |
| Any size | a large share of URLs are "Discovered - currently not indexed" |

These are **rough estimates, not limits**. Google gives no number for "a large share". Our
25% is a course choice.

### Two fixes that do not work

- **`noindex` does not save crawling.** Google must request a page to see its `noindex`.
- **Do not use robots.txt to move crawl budget for a while.** Use it for URLs that you do
  not want crawled at all.

Google says that a page blocked by robots.txt only gives its crawling to other pages if
the site is already at its crawl capacity limit.

### Today's finding

| | By name | Really Googlebot |
|---|---|---|
| Requests with parameters, such as `?sort=price` | 13% | **35%** |

The false Googlebots hide what the real one does. But 35% still gives **Quillfern no
reason to act**: it has 64 pages that rarely change, and Google requests new guides the
same day. `countyarchive.example` has 1.2 million pages, and does not need to act either.

Our check also flags a site with 180 pages. Its recipes are near copies of each other.
**A flag tells you to look. It does not tell you that crawling is the problem.**

---

## Exercises

**Builders**: copy `verifybot.py`, then write `crawlwaste.py`.

```bash
pytest week-10/day-2/build -v
```

**Strategists**: use `crawl_classes.csv` and `crawl_sites.csv`, in `seolab/data/week10/`.
Then write `CRAWL_BUDGET.md`.

```bash
pytest week-10/day-2/strategy -v
```

**Together, in the live hour:** a manager sees "35% wasted" and asks for a project to fix
it. Give your answer in under one minute, with the fact that would change your mind.

---

## Predict-then-run

A site has 9,999 pages, and they change every day. What will `reasons_to_act` say? Would
you give its owner the same answer?

---

## Before you close the laptop

Commit, push, fill in the signal log.

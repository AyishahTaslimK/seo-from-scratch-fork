# Day 2 — Where links point, and a mistake in a famous paper

> **By the end of today** you can work out internal PageRank, check a published formula,
> and say what the result does not mean.

---

## Read first

- [ ] Brin and Page, 1998 — [The Anatomy of a Large-Scale Hypertextual Web Search Engine](https://research.google.com/pubs/archive/334.pdf): section 2.1 · 12 min
- [ ] Google — [A guide to Google Search ranking systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide): link analysis and PageRank · 4 min

---

## What you need to know

### Draw this first

Draw the five-page site in `strategy/show_flow.py`. Put 0.2 beside each page, and write
how much each link carries. Work out the home page's new rank before you run any code.

### PageRank in one round

1. Every page gets a small share to begin with.
2. Each page divides 85% of its old rank equally between the pages that it links to. That
   85% is the **damping** factor.
3. Repeat, using the new ranks, until they settle.

A page with no links out is **stuck**. If you do nothing about it, part of the total
disappears. Our version shares a stuck page's rank between all of the pages.

### Today's finding: check the paper

The paper gives this formula:

    PR(A) = (1 - d) + d (PR(T1)/C(T1) + ... + PR(Tn)/C(Tn))

It also says that all the ranks add up to one. **Try it, and they do not.** When no page is
stuck, they add up to the number of pages: **4** for our four-page example, and **56** for
Quillfern. Change `(1 - d)` to `(1 - d) / number of pages`, and they add up to 1. The
order of the pages stays the same.

Even an important paper can contain a mistake. Trying it on a small example took four
pages.

### Why menu pages come first

**Six pages hold 58% of Quillfern's internal PageRank:** the home page and the five other
pages in the menu. Every page links to them. The lanternleaf is 52nd out of 56.

That does not make delivery more valuable than the plants. Internal PageRank describes
your links. It knows nothing about sales, readers, page quality, or links from other
sites. Google says that how PageRank works has changed a lot since 1998, and that it is
just one of many signals. **Never use this number to predict a position on Google.**

---

## Exercises

**Builders**: write `pagerank.py`. Do not copy from `seolab.bench`.

```bash
pytest week-06/day-2/build -v
```

**Strategists**: write `flow.py`, run `show_flow.py`, then write `FLOW.md`.

```bash
cd week-06/day-2/strategy && python3 show_flow.py
```

Then, from the course folder:

```bash
pytest week-06/day-2/strategy -v
```

**Together, in the live hour:** the Builder runs both versions on four pages. The
Strategist explains the two totals without using the word "normalise". Then agree on one
thing that neither version can tell the owner.

---

## Predict-then-run

If you add a link to the lanternleaf from every page's menu, what will happen to its
rank? What will happen to the other pages' ranks? Would that help any shopper?

---

## Before you close the laptop

Add to Project 1. Commit, push, fill in the signal log.

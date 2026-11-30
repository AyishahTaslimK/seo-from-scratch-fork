# Day 3 — Different words, same job

> **By the end of today** you can group searches by the results they share and score the
> groups against a person's judgement (B), or correct a program's groups by hand (S).

---

## Read first

- [ ] Google — [A guide to Google Search ranking systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide): BERT, and other systems that deal with meaning · 8 min
- [ ] `seolab/data/keywords/judged_pairs.csv`: read all 36 pairs, and argue with at least one · 10 min

---

## What you need to know

### Draw this first

Write six searches on sticky notes: `unkillable plants`, `best first houseplant`,
`plant shop leeds`, `plant shop bristol`, `monstera care` and `buy monstera`. First group
them by the words they share. Then group them by the page each person needs.

### Two ways to compare searches

**Word overlap** counts the words that two searches share. **Shared results** counts the
text results on both of their results pages. If a search engine shows the same pages for
two searches, one page may be able to answer both.

### Groups have heads

Take the searches in order of volume. Each one joins the group whose **head** (its main
search) it is most like, if they share at least four results. Otherwise, it starts a new
group. Compare it only with heads. If you link every pair that shares enough results, and
treat everything connected as one group, then A can connect to B, and B to C, when A and
C have nothing in common. That is called **chaining**.

### Today's finding

Each method is scored on the same 36 pairs. In 18 of them, one page could answer both
searches. In the other 18, it could not.

| Method | Joined, rightly | Joined, wrongly | Missed |
|---|---|---|---|
| Word overlap of 0.4, with heads | 4 | 7 | 14 |
| Four shared results, with heads | 17 | 0 | 1 |
| Four shared results, with chaining | 18 | 3 | 0 |

**Word overlap joins the Leeds and Bristol shops, and misses that `unkillable plants` and
`best first houseplant` need the same page.** Chaining joins care searches to buying ones,
through `monstera` and `snake plant`, which are mixed.

### What this does not prove

**The course made these results pages from the very tasks we are trying to find. That
gives shared results a big advantage here.** On real results pages, it may do worse. With
only 36 pairs, one more or one fewer is not evidence that a method is better. The minimum
of four is also a course choice: with three, two wrong pairs are joined, and with five,
six right ones are missed.

---

## Exercises

**Builders**: write `cluster.py`.

```bash
pytest week-03/day-3/build -v
```

**Strategists**: finish `clusters.csv`, then write `CLUSTER_NOTES.md`.

```bash
cd week-03/day-3/strategy && python3 compare_serps.py "buy monstera" "monstera plant for sale"
```

Then, from the course folder:

```bash
pytest week-03/day-3/strategy -v
```

**Together, in the live hour:** the Builder finds the one right pair that the program
missed. The Strategist finds out why from the results pages. Then decide: should the code
change, or should a person correct the group?

---

## Predict-then-run

Cover the finding. Will word overlap make more groups than shared results, or fewer?
Write down your reason.

---

## Before you close the laptop

Commit, push, fill in the signal log.

# Day 2 — Answer the reader

> **By the end of today** you can check whether each of a reader's questions is answered
> in one sentence (B), or write a brief that shows which answers are missing (S).

---

## Read first

- [ ] Google — [Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) · 15 min
- [ ] Google — [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies): keyword stuffing · 3 min

---

## What you need to know

### Draw this first

Draw a reader with a speech bubble for each of their questions. Then take a page and
underline the one sentence that answers each bubble. Which bubbles are left over?

### A brief is about a reader

A brief names the reader, what they are trying to do, and what they need to know. Beside
each question goes the fact that answers it, or **"none"** and the person who would know.
Without "none", a writer may fill the gap by guessing.

### Put the useful part first

Answer the main question near the top, then explain. `words_before` counts the words that
come before an answer. There is no correct number, but a long wait needs a reason.

### Today's finding

| For `how often to water houseplants` | Quillfern's page | A keyword-stuffed page |
|---|---|---|
| Bench position | 3 | **1** |
| Questions answered | 4 of 5 | **0 of 5** |

**The stuffed page wins on the bench, and tells the reader nothing.** The bench rewards
the words of a search and cannot tell that they say nothing. Keyword stuffing breaks
Google's spam policies. Use the bench to find faults, never as something to please.

Our check has limits too. It looks for words, so it can accept a bad answer that contains
the right ones. Only a person can tell whether an answer is any good.

---

## Exercises

**Builders**: write `coverage.py`.

```bash
pytest week-04/day-2/build -v
```

**Strategists**: write `BRIEFS.md`.

```bash
pytest week-04/day-2/strategy -v
```

**Together, in the live hour:** the Strategist writes one sentence that passes the check
and still fails the reader. The Builder decides whether to change the code, or to leave
that judgement to a person.

---

## Predict-then-run

Read `seolab/data/week4/watering_stuffed.html`. Before you run anything, write down its
position on the bench, and how many of the five questions it answers.

---

## Before you close the laptop

Commit, push, fill in the signal log.

# Day 4 — One page for each job

> **By the end of today** you can find gaps and competing pages (B), or choose one main
> page for every group and say what should happen to it (S).

---

## Read first

- [ ] Google — [SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide): the parts on site organisation and duplicate content · 10 min
- [ ] Your own week 1 stage report or stage map · 10 min

---

## What you need to know

### Draw this first

Draw two columns: groups of searches on the left, Quillfern's pages on the right. Draw a
line from each group to the pages that appeared for it. A group with no line may be a
gap. A group with several lines may have competing pages.

### A gap is a question

The data only includes pages that search engines have shown. If a group has no page, ask
in this order:

1. Does the page already exist?
2. If it does, which stage loses it? Use week 1's check.
3. If it does not, should this business make one?

### Today's finding

**Quillfern has five gaps. Two of them already have a finished page.**

| Group | What is wrong |
|---|---|
| `how to repot a houseplant` | `/guides/repotting` is blocked by robots.txt |
| `self watering plant pots` | `/pots/self-watering` has no real link and is not in the sitemap |
| `snake plant care` | no page exists |
| `plant gifts` | no page exists |
| `plants for cats and low light` | no page exists, and any page would need checked safety facts |

Anyone who started writing after reading the gap list would have written two pages twice.

### When pages compete

Two or more pages that do **the same job** can split the same searches. Three beginner
pages share their group's impressions: about 45%, 35% and 20%. Two low-light pages share
theirs too, but one helps people choose and the other sells. They do different jobs, so
both can stay.

Splitting impressions does not prove that the pages harm each other. Before you merge any
pages, check the links to each one, its visits, and what it does better than the others.

### Five actions

| Action | When |
|---|---|
| **keep** | this is the right page, though it may still need work in week 4 |
| **fix** | the page exists, but is lost before ranking |
| **merge** | several pages do the same job |
| **new** | no page exists, and the business should make one |
| **skip** | it is not worth a page now, or we cannot answer it safely |

---

## Exercises

**Builders**: write `map_pages.py`.

```bash
pytest week-03/day-4/build -v
```

**Strategists**: copy your `clusters.csv`, run `show_pages.py`, then fill in
`KEYWORD_MAP.csv` and write `MAP_NOTES.md`.

```bash
cd week-03/day-4/strategy && python3 show_pages.py
```

Then, from the course folder:

```bash
pytest week-03/day-4/strategy -v
```

**Together, in the live hour:** the Builder lists the gaps. For each one, the Strategist
says what to check before giving it an action. Then the Builder runs that check.

---

## Predict-then-run

`/plants/aloe` is indexed but never appears for a search about aloe. Should its group's
action be fix, keep or new? Check your answer with `seolab.bench`, and explain why this
map has no aloe group.

---

## Before you close the laptop

Commit, push, fill in the signal log.

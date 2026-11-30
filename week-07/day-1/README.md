# Day 1 — Before and after the script

> **By the end of today** you can compare a page's raw and rendered HTML, and say what
> depends on a script and why that matters.

---

## Read first

- [ ] Google — [Understand the JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) · 15 min
- [ ] Google — [Fix lazy-loaded content](https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading) · 5 min

---

## What you need to know

### Draw this first

Draw two boxes: the HTML from the server (**raw**) and the page after its scripts have run
(**rendered**). Put the title, main text, links, canonical and robots tag in the box where
each one first appears. What is left if the script fails?

### Google can run scripts

Google crawls a page, renders it, then indexes it. If a script adds useful text, Google
can usually see it. But scripts can fail, and other crawlers may not run them. Google
says that rendering on the server is still a great idea, because it is faster for people
and crawlers, and not every bot can run JavaScript.

### Never start with a noindex that you want removed

If Google finds a `noindex`, it may skip rendering and never run your script. **If you
want a page indexed, do not put a `noindex` in the HTML that the server sends.**

### Keep the canonical the same

If you use a script to set a canonical, do not let it change the one the server sent.

### Today's finding

**Four of the eight recorded pages depend on a script in a way that matters:**

| Page | What the script does |
|---|---|
| `/plant-finder` | adds all the text. Its choices still are not links |
| `/plants` | adds the plants and their links |
| `/plants/monstera` | changes the canonical to `/plants` |
| `/plants/zz-plant` | removes the `noindex`, if it ever runs |

Our check says "most text" when at least half of the different words are missing from the
raw page. That limit is a course choice. A single missing price can matter more.

---

## Exercises

**Builders**: write `renderdiff.py`.

```bash
pytest week-07/day-1/build -v
```

**Strategists**: compare the recordings, then write `RENDERING.md`.

```bash
cd week-07/day-1/strategy && python3 show_recording.py /plants/zz-plant
```

Then, from the course folder:

```bash
pytest week-07/day-1/strategy -v
```

**Together, in the live hour:** the Builder shows only the raw HTML. The Strategist lists
what a visitor and a crawler can and cannot use. Then open the rendered page and compare.

---

## Predict-then-run

A server sends a page with a `noindex`, and a script removes it. Will Google index the
page? Choose *yes*, *no* or *cannot be sure*, and write down why.

---

## Before you close the laptop

Commit, push, fill in the signal log.

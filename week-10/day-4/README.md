# Day 4 — From 42 symptoms to 25 causes

> **By the end of today** you have one audit command that works on any site (B), or a
> list of causes, in an order that you can defend (S).

---

## Read first

- [ ] Google — [Debug drops in Google Search traffic](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops): "Technical issues" · 5 min. Some issues affect a whole site, and others affect only some pages
- [ ] Your own notes from weeks 4, 5, 6 and 8 · 20 min. Choose one check that raised a false alarm

---

## What you need to know

### Draw this first

Draw six pages that all link to one broken page. Circle everything that a person must
change. Then cut the links into a category page. Which other pages are now lost?

### One cause is one thing that somebody changes

| Cause | Its "change": what somebody changes |
|---|---|
| blocked | the robots rule, such as `disallow: /guides/re` |
| noindex | the page's URL |
| broken page | the URL that fails, at the end of any redirects |
| redirect loop | the first URL in the loop, in alphabetical order. Leave out any URL that only leads to the loop |
| redirect chain | the last URL that redirects: the extra stop |
| wrong redirect | the last URL, where people end up |
| canonical | the URL that the canonical names |
| duplicate title | the title |
| no links | the page's URL |
| structured data | the folder that the pages are in, such as `/plants` |

Sometimes the change is a clue that leads to the person's real job. For "wrong redirect",
it is where the redirect ends, so one bad rule is one finding. **For a "canonical", fix
the tag on the affected pages, not the page that it names.**

If a category page is blocked or broken, a crawler cannot see its links. The pages under
it then seem to have no links. **Fix the category page first, and crawl again.**

### Put them in order

```
score = impact × confidence ÷ effort
```

Each is from 1 to 3, and all three are opinions. Say why you chose them. Then change one,
and see if the order changes.

### Today's finding

Quillfern has **42 symptoms, but only 25 causes**. With our starting scores, `blocked`
comes first. Change its effort from 1 to 2, and `canonical` comes first. **The order is a
decision for people to discuss. It is not a measurement.**

These are possible causes, not all faults. For example, `disallow: /wholesale` may be
there on purpose. Ask the owner.

---

## Exercises

**Builders**: copy six modules from weeks 4, 5 and 8, then write `kit.py`. It should work
on any site, so do not write "quillfern" in it. Run it from its folder:

```bash
cd week-10/day-4/build && python3 kit.py quillfern.example
```

Then, from the course folder:

```bash
pytest week-10/day-4/build -v
```

**Strategists**: group `seolab/data/week10/symptoms.csv` into `CAUSES.csv`, then write
`ORDER.md`. `site_facts` shows facts about any page, but does not judge them.

```bash
python3 -m seolab.site_facts quillfern.example --url /guides/repotting
```

```bash
pytest week-10/day-4/strategy -v
```

**Together, in the live hour:** compare your first five. Find one score that you disagree
about, and name the evidence that would settle it.

---

## Predict-then-run

Return 503 for a category page that links to ten products. Nothing else links to them,
but they are in the sitemap. How many symptoms and causes will there be? Draw it first.

---

## Before you close the laptop

Commit, push, fill in the signal log. **Do not change `kit.py` after today.** Friday's
test checks that your copy is the same.

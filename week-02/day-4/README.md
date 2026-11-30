# Day 4 — Compare like with like

> **By the end of today** you can choose periods with matching weekdays, compare the same
> pages in both, and allow for a season while saying what that cannot show.

---

## Read first

- [ ] Google — [Debugging drops in Google Search traffic](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops): comparing periods, and seasonality · 10 min
- [ ] Search Console Help — [Performance report](https://support.google.com/webmasters/answer/7576553): date ranges and preliminary data · 5 min

---

## What you need to know

### Draw this first

Draw a timeline with four boxes: this year's `before` and `after`, and the same two boxes
a year earlier. Mark the Monday that starts each one. You will compare both across a row
and between the rows.

### Whole weeks

Quillfern is busiest at weekends. Use periods of 7, 14 or 28 days, so that each one has
the same number of weekends. For last year, go back **364 days**, which is exactly 52
weeks. If you go back 365 days, every date lands on a different weekday.

Search Console's newest data can be preliminary, so end your period a few days ago. Its
days also follow the time in California, which may not match your analytics tool.

### Compare the same pages

Compare each page with itself, and use only pages that are in both periods. Otherwise, a
new page can make it look as if the old ones grew.

### Allow for the season, roughly

If clicks rose 13.8% between the same weeks last year, expect about the same this year.
Multiply each page's `before` clicks by 1.138 and see whether `after` is higher.

### Today's finding

**Clicks rose on 19 of 22 pages. Only 13 pages rose by more than last year's seasonal
rise.** This check is rough. It assumes that every page has the same season, that last
year was normal, and that nothing else changed. We know the last one is false, because
searches for the shop's name rose too. This check shows where to look next. It does not
show a cause.

---

## Exercises

**Builders**: write `compare.py`.

```bash
pytest week-02/day-4/build -v
```

**Strategists**: run `show_compare.py`, then write `BASELINE.md`.

```bash
cd week-02/day-4/strategy && python3 show_compare.py
```

Then, from the course folder:

```bash
pytest week-02/day-4/strategy -v
```

**Together, in the live hour:** choose a page that rose, but by less than the season. The
Builder shows its numbers. The Strategist explains them to the shop's owner in two
sentences, without calling it a fall or a success.

---

## Predict-then-run

Which pages do you think rose because more people searched for the shop's name? Write
them down, then look for them in the table. What would you need to know to be sure?

---

## Before you close the laptop

Commit, push, fill in the signal log. Check that your own site is verified.

# Day 2 — Three tables that disagree

> **By the end of today** you can reconcile the property, search and page totals, and
> explain each gap.

---

## Read first

- [ ] Google Search Central — [A deep dive into performance data filtering and limits](https://developers.google.com/search/blog/2022/10/performance-data-deep-dive) · 12 min. It is from 2022, so check its limits against the help pages below
- [ ] Search Console Help — [About Search Console data](https://support.google.com/webmasters/answer/96568) · 6 min
- [ ] Search Console Help — [Export data](https://support.google.com/webmasters/answer/12919797) · 3 min

---

## What you need to know

### Draw this first

Draw one results page that shows two Quillfern pages. Under it, write how many
impressions the property gets, and how many each page gets.

### Searches go missing on purpose

Search Console leaves rare searches out of its tables to protect people's privacy. Google
calls them **anonymized queries**. Their clicks still count in the chart totals, unless
you filter by search. So the rows add up to less than the chart, and filtering can make a
total fall without anything having changed.

Row limits can hide more: an export from the report stops at 1,000 rows. The export also
turns a missing value (shown as `~` or `-` in the report) into 0.

### Property or page?

| Grouped by | Two of your pages in one results page count as |
|---|---|
| Property | 1 impression |
| Page | 1 impression for each page |

Neither is wrong. Always say which one you used.

### Today's finding

**Between 26 October and 22 November, the tables disagree in both directions.** The listed
searches are missing 1,068 of 5,877 clicks (18.2%). The page table has 7,616 *more*
impressions than the property. In this data, the property and page clicks match. On a
real site, small differences are normal.

---

## Exercises

**Builders**: write `reconcile.py`.

```bash
pytest week-02/day-2/build -v
```

**Strategists**: run `show_gaps.py`, then write `GAPS.md`.

```bash
cd week-02/day-2/strategy && python3 show_gaps.py
```

Then, from the course folder:

```bash
pytest week-02/day-2/strategy -v
```

**Together, in the live hour:** the Strategist writes one false claim based on the search
table. The Builder finds the number that proves it wrong. Then swap.

---

## Predict-then-run

You filter a report to searches that contain `plant`, then to searches that do not. Will
the two click totals add up to the property's total? Write down why or why not.

---

## Before you close the laptop

Commit, push, fill in the signal log.

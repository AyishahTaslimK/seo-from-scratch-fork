# Day 1 — What dropped, where and when?

> **By the end of today** you can take the season out of a drop and find where it began
> (B), or compare five causes without choosing too soon (S).

---

## Read first

- [ ] Google — [Debugging drops in Google Search traffic](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops) · 20 min
- [ ] Google — [Core updates](https://developers.google.com/search/docs/appearance/core-updates): what to check after one · 10 min
- [ ] Google — [Search Status Dashboard](https://status.search.google.com/summary) and Search Console Help — [Data anomalies](https://support.google.com/webmasters/answer/6211453): find one entry on each · 10 min

---

## What you need to know

### Draw this first

Draw a line for this year's clicks, and one for last year's. Make both fall in November,
but make this year's fall further. Shade the part that the season does not explain. That
is what you are investigating.

### Five causes to compare

| Cause | Where to look |
|---|---|
| **Season** | the same weeks in earlier years |
| **Reporting** | the Data anomalies page, and your server logs |
| **Site** | releases, the Page Indexing report, and the pages themselves |
| **Demand** | searches for your main topics, and offers that started or ended |
| **Search update** | the Search Status Dashboard |

Google says to wait until **at least a full week after a core update ends** before you
look at its effect in Search Console. Then compare that week with a week before the update
**began**. A drop after an update does not mean that your pages are bad.

### A date that fits is a clue

Two events can happen in the same week. A good investigation says what would **rule out**
each cause, and checks that first. It says "this explanation fits best", not "this is why".

### Today's finding

Clicks fell by **24.1%**, but at this time last year they fell by 9.9%.

| Group | Unexplained clicks | Impressions | CTR | Position |
|---|---|---|---|---|
| **Mobile guides** | **−849** | **−64.1%** | −1.1% | +0.1 |
| The other three groups | +23, +32 and +78 | | | |

The drop began in the week that a new mobile template for guides went live. **The core
update began after that.** A site problem fits best, but this data does not prove it.

There is also a surprise: overall CTR went **up** by 6.5%. Each group's changed by much
less. Guides have a lower CTR than tools. When they lost impressions, they became a
smaller part of the average. **When the mix changes, the average can change too.**

We used only one earlier year. That is a weak way to measure a season, so say so.

---

## Exercises

**Builders**: write `drop.py`.

```bash
pytest week-11/day-1/build -v
```

**Strategists**: use `drop_summary.csv` and `events.csv`, in `seolab/data/week11/`. Then
write `DROP.md`.

```bash
pytest week-11/day-1/strategy -v
```

**Together, in the live hour:** give each person one cause to defend. They say what would
prove them wrong, then the class chooses the first check.

---

## Predict-then-run

A group loses half its clicks. Its impressions stay the same, and its average position
goes from 3 to 8. Write down the causes you would look at first. How are they different
from today's?

---

## Before you close the laptop

Commit, push, fill in the signal log.

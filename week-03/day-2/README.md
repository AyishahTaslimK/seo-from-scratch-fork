# Day 2 — Four sources, none of them complete

> **By the end of today** you can turn messy keyword lists into one clean list (B), or
> build a keyword sheet and say what each source can and cannot show (S).

---

## Read first

- [ ] Google Trends Help — [About Google Trends data](https://support.google.com/trends/answer/4365533): how the data is normalised · 8 min
- [ ] Google Ads Help — [About Keyword Planner's historical metrics](https://support.google.com/google-ads/answer/3022575): average monthly searches, close variants and rounding · 8 min. This is an advertising tool. Read it to learn what "volume" means. You do not need an account

---

## What you need to know

### Draw this first

Draw four overlapping circles, one for each source. Put `self watering plant pots` in
the right place. Which circle can it not be in, and why?

### What each source can show

| Source | It shows | It cannot show |
|---|---|---|
| Search Console | searches your site appeared for | searches you never appear for, and rare ones |
| Suggestions | words that people may use | how often they use them |
| Volumes | a rough size | whether those people would buy from you |
| Competitors | where another site ranks | whether that search is worth having |

Customer emails and questions asked in your shops are a fifth source. They are often the
best one.

### Volume is rough

Google's advertising tool groups a keyword with its close variants and rounds the
numbers. Two keywords' volumes may therefore count some of the same searches. Do not add
them up, and do not turn a range into one number.

### Interest from 0 to 100

Google Trends compares a term's share of all searches and scales the result to 0–100. Our
invented seasons table is simpler: each topic is scaled to **its own** busiest month. A
100 for gifts and a 100 for repotting could be very different numbers of searches.

### Today's finding

**The four files have 205 rows. That looks like 163 different keywords, but once cleaned
there are 69.** Capitals, extra spaces and question marks account for the rest. Search
Console is missing 19 of the 69, including `self watering plant pots`. The reason
turns up on Thursday.

---

## Exercises

**Builders**: write `expand.py`.

```bash
pytest week-03/day-2/build -v
```

**Strategists**: fill in `keyword_sheet.csv`, then write `SOURCES_NOTES.md`.

```bash
cd week-03/day-2/strategy && python3 show_sources.py pots
```

Then, from the course folder:

```bash
pytest week-03/day-2/strategy -v
```

**Together, in the live hour:** the Builder lists the 19 keywords that Search Console is
missing. The Strategist picks three the shop should care about and says why. Then both
guess why each one is missing.

---

## Predict-then-run

How many of the 205 rows do you think will be left after cleaning? Write it down, then
name two ways in which one search can look like several.

---

## Before you close the laptop

Commit, push, fill in the signal log.

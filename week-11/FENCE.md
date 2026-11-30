# Week 11 — Concept fence

## Allowed

**Everything from weeks 1 to 10**, plus:

- Taking the season out of a change, and finding which group and metric changed
- Causes that compete, and what would rule each one out
- Forecasts as ranges, tested on weeks they have not seen
- Page tests, matched pairs and random groups
- Difference in differences, placebo periods, false alarms and intervals
- **Saying how far a test supports a cause**, for its pages, its change and its weeks
- **Builders:** `random` with a fixed seed, and logs from `math`

## Not yet

Saying why a change happened when there was no test · showing different people different
versions of a page (cut) · Bayesian models, including CausalImpact (cut: you can read
about it, but this course does not build it) · a test on a real site (cut: most students' sites have too few pages and
clicks) · changes to a real site (week 12)

---

## Why "run again" is a real result

A test can show a gain, show that any gain is too small to matter, or show neither.
"Neither" is common, and it means the test needs more data. People feel they must turn it
into a yes or a no. If you do that, the decision comes from how you feel, not from the
test.

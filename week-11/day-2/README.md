# Day 2 — A forecast is a range

> **By the end of today** you can test a forecast on weeks it has not seen (B), or write
> a low, expected and high forecast, with what must be true for each (S).

---

## Read first

- [ ] Hyndman and Athanasopoulos — [Forecasting: Principles and Practice, chapter 5](https://otexts.com/fpp3/toolbox.html): 5.2 (simple methods), 5.8 (accuracy) and 5.10 (cross-validation) · 25 min. Skip the R code

---

## What you need to know

### Draw this first

Draw 20 weeks in a row. Use the first 12 to forecast the next 4, and hide the rest. Then
use 16 weeks to forecast the last 4. Why can't the second forecast use week 18?

### Two simple methods

| Method | What it does |
|---|---|
| `recent` | repeats the average of the last four weeks |
| `seasonal` | uses the same weeks last year, times recent growth |

The chapter calls methods like these **benchmarks**. If a more complex method cannot beat
them on weeks it has not seen, it is not worth using. Our `seasonal` adds growth to the
chapter's "seasonal naïve" method.

### Never test a forecast on weeks it has seen

A method can copy the past very well and still forecast badly. So we go back to 12
points in the past. At each one, the method sees **only earlier weeks**. Then we compare
its forecast with what happened next.

### Today's finding

| Method | Average error in 12 tests | Next eight weeks |
|---|---|---|
| `recent` | **35.9%** | 5,300 |
| `seasonal` | **6.8%** | **6,531** (6,151 to 6,892) |

After eight tests, we used their results to set a range. The other four results were all
inside it. **That is encouraging, but it is only four.** We call this a range of past
results, not a 95% range.

A forecast says what might happen **if things carry on in the same way**. It cannot say
what your SEO work will add, and it cannot see next week's broken template.

---

## Exercises

**Builders**: write `forecast.py`.

```bash
pytest week-11/day-2/build -v
```

**Strategists**: use `forecast_tests.csv` and `forecast_next.json`, in
`seolab/data/week11/`. Then write `FORECAST.md`.

```bash
pytest week-11/day-2/strategy -v
```

**Together, in the live hour:** an owner says "just give me one number". Give them a
range, what must be true, and the date when you will check it.

---

## Predict-then-run

This data has a clear season. What if it had none, and only changed by chance? Would
`seasonal` still win? Write down why, then test it with 156 random numbers.

---

## Before you close the laptop

Commit, push, fill in the signal log.

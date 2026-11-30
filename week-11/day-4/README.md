# Day 4 — What the season does, and what chance does

> **By the end of today** you can measure a test against its control pages, and how often
> chance looks like an effect (B), or follow your plan when you don't like the result (S).

---

## Read first

- [ ] Evan Miller — [How Not To Run an A/B Test](https://www.evanmiller.org/how-not-to-run-an-ab-test.html) · 15 min
- [ ] Brodersen and others — [Inferring causal impact using Bayesian structural time-series models](https://research.google/pubs/inferring-causal-impact-using-bayesian-structural-time-series-models/): the summary · 5 min. It is another way to use control data. **We do not build it.** Its controls must not be affected by the change either

---

## What you need to know

### Draw this first

Draw two lines that both rise in spring: the test pages and the control pages. Make the
test line rise a little more. Mark the part that "before and after" would count, then the
part that is left after you take away the control line's rise.

### Difference in differences

```
effect = (the test page's change) − (its control page's change)
```

We do this for each pair, then find the average. If something affects both pages in the
same way, such as spring, most of it cancels out. It only works if the two pages would
have changed in similar ways without the test. **Pairs make that more likely, but they do
not prove it.** A placebo period is one check.

### What can chance do?

Inside each pair, chance chose the test page. If the change did nothing, the two pages
could have swapped places. Swapping them turns that pair's difference from plus to minus,
or the other way round. So we change the signs at random 1,000 times, and see how often
chance gives a result as big as ours.

The **interval** lists the effects that our data does not rule out. Our 5% level is a
common choice, and it is the course's. It treats each page as a unit, so a link from one
page to another could still affect its result.

### Today's finding

**We planted no effect at all.** The titles change nothing in this invented data, but the
person analysing a test would not know that.

| Period | Before and after | Compared with control pages | Interval |
|---|---|---|---|
| The test | **+12.7%** | +4.9% | **−1% to +12%** |
| Placebo: nothing changed | **+40.0%** | +2.4% | −5% to +10% |

Before and after calls spring a win. The control pages remove most of it, but not all.
"+4.9%" looks good, but the data also fits a small loss. The plan says **run again**.
**An interval that includes 0 does not show that there is no effect.**

### Looking early

| When we look, if there is no real effect | A false alarm in |
|---|---|
| Once, at the end | **5.0%** of tests |
| After each of four weeks, and stop at any alarm | **11.7%** of tests |

The rates depend on the data. Evan Miller's example is a different kind of test, and
checks after every single observation. Its rate reaches 26.1%. You can look early for
**faults**. Do not stop because a number looks good, unless the plan allows it and uses
the right method.

---

## Exercises

**Builders**: write `effect.py`. Its last test takes a few seconds.

```bash
pytest week-11/day-4/build -v
```

**Strategists**: use `results.json` and `plan.json`, in `seolab/data/week11/`. Then write
`RESULT.md`.

```bash
pytest week-11/day-4/strategy -v
```

**Together, in the live hour:** a manager says, "It's +4.9%, so ship it." Show them the
interval, the rule and the placebo period. Then say what it would cost to run again.

---

## Predict-then-run

Someone looks at the results, then gives each test page the control page that did worst
out of its own and the ones in the pairs on either side. Will the effect go up or down?
What about in the placebo period? Write your guess. Your instructor will show you the
answer on Friday.

---

## Before you close the laptop

Commit, push, fill in the signal log.

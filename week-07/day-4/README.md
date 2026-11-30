# Day 4 — Find out why, then choose one fix

> **By the end of today** you can split LCP into four parts, choose the first one to fix,
> and say when a lab test cannot explain a problem.

---

## Read first

- [ ] web.dev — [Optimize Largest Contentful Paint](https://web.dev/articles/optimize-lcp): the LCP breakdown, and resource load delay · 15 min
- [ ] web.dev — [Why lab and field data can be different](https://web.dev/articles/lab-and-field-data-differences) · 10 min
- [ ] web.dev — [The business impact of Core Web Vitals](https://web.dev/case-studies/vitals-business-impact) · 5 min. These success stories were chosen to make a point. They do not show what will happen on your site

---

## What you need to know

### Draw this first

Draw a line from 0 to 3,950 ms. Mark 780, 2,450 and 3,700 on it. Label the four parts,
and circle the one that you think is the problem.

### The four parts of LCP

| Part | From | To | Rough share |
|---|---|---|---|
| **TTFB** | start of the visit | first part of the HTML | 40% |
| **Load delay** | first part of the HTML | the image starts to load | under 10% |
| **Load time** | the image starts to load | it has loaded | 40% |
| **Render delay** | it has loaded | it appears on the screen | under 10% |

If the largest thing is text in a font that the device already has, the two middle parts
are 0. web.dev calls these shares **guidelines, not strict rules**. It also says that if
LCP is always good, they do not really matter.

### Two kinds of data

| Data | Good for |
|---|---|
| **Field**, from real visits | choosing what to fix |
| **Lab**, from a controlled test | finding out why, and testing a change before it goes live |

web.dev says to use field data to decide what matters most. A lab test loads one page on
one device and one connection. Your visitors have many. Field data also takes time to
change: Google's Chrome UX Report uses a rolling 28-day window.

### Today's finding

**The fast laptop's LCP was 1,480 ms, so the problem did not show. On a slow phone, it was
3,950 ms, and 1,670 ms of that was waiting for the image to *start* loading.** In the
recorded HTML, the main image has `loading="lazy"`. web.dev says never to do that to your
LCP image.

That gives us a good lead on one cause. **These lab runs cannot explain the other two
problems.** To find out why taps are slow (INP), you must use the page. To find out
why the guide moves (CLS), record the page as it loads and as someone scrolls. If you do
not know the cause, your first job is to find it.

---

## Exercises

**Builders**: write `waterfall.py`.

```bash
pytest week-07/day-4/build -v
```

**Strategists**: run `show_lab.py`, then write `SPEED_FIXES.md`.

```bash
cd week-07/day-4/strategy && python3 show_lab.py
```

Then, from the course folder:

```bash
pytest week-07/day-4/strategy -v
```

**Together, in the live hour:** the Builder gives only the four times for the product's
slow-phone run. The Strategist works out the four parts and chooses a fix. Then find
evidence for it in the recorded HTML.

---

## Predict-then-run

The gift page's first response (TTFB) takes 2,600 ms in the lab. It has had 14 real
visits. Is it the next thing to fix? Write down what you would want to know first.

---

## Before you close the laptop

Commit, push, fill in the signal log.

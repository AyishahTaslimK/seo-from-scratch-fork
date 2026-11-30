# Day 4 — Is it live, and what else changed?

> **By the end of today** you have checked what your changes really did. Your case study
> keeps "Delivered" and "Not known yet" apart, and you have booked a re-measure.

---

## Read first

- [ ] Google — [Ask Google to recrawl your URLs](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl) · 5 min
- [ ] Google SRE — [Postmortem culture](https://sre.google/sre-book/postmortem-culture/): the parts about blameless writing · 15 min. It is about systems that fail, but it shows how to write about a mistake without blaming people

---

## What you need to know

### Draw this first

Draw one page twice: before and after. Fill in its status, redirect, title, description,
h1, canonical and robots rules. Circle the one that you **meant** to change. Now look at
all the others.

### Delivered does not mean better

| When | What you can prove |
|---|---|
| **Today** | what the page and its headers say, and what else changed |
| **Days or weeks later** | whether Google crawled it, using URL Inspection |
| **After at least 28 full days** | what happened to clicks and impressions. But without a control group, not **why** |

Google says crawling can take from a few days to a few weeks. Asking again for the same
URL will not speed it up, and asking does not guarantee that the page will be in results.
Its starter guide says that some changes may take several months to show. It suggests
waiting a few weeks before you judge most work. Our 28 days are a course choice.

### Today's finding

Practise first. Harbour Loaf is an invented bakery. Compare the two copies in
`seolab/data/week12/` with its six planned changes in `changes.csv`:

| Result | How many |
|---|---|
| delivered | 3 |
| not delivered | 1 |
| wrong starting point | 1 |
| not fetched | 1 |

**One of the three delivered changes did harm.** `/bread` has its new title, but the same
release added `noindex`. If you only check the title, you will report a success while the
page tells Google to leave it out. **Compare the whole page, not only your change.**

### The re-measure

Write down the date when the last change went live. **28 full days must pass** after it,
so the re-measure is at least 29 days later. Allow a few extra days for the final data
to arrive. Put it in someone's calendar, and write down what you will compare. If more
changes go live, move the date.

---

## Exercises

### 1. Practise on Harbour Loaf

**Builders**: copy `directives.py` from week 5, then write `delivery.py`.

```bash
pytest week-12/day-4/build -v
```

**Strategists**: look at both copies, from the course folder:

```bash
python3 -m seolab.site_facts www.harbourloaf.example --folder seolab/data/week12/before
```

```bash
python3 -m seolab.site_facts www.harbourloaf.example --folder seolab/data/week12/after
```

Add `--url /bread` to see one page's HTML. Then fill in `strategy/PRACTICE.csv` with one
row for each change, in these columns:

| Column | What goes in it |
|---|---|
| `url`, `what` | as they are in `changes.csv` |
| `result` | `not fetched`, `wrong starting point` (the first copy doesn't match "was"), `delivered` or `not delivered`. Use the first that fits |
| `side_effect` | any signal that changed on that page but was not planned, or `none`. If a planned redirect is live, its other signals are meant to change |
| `evidence` | what you saw in both copies (five words or more) |

If a page is in neither copy, `site_facts` says that a crawler did not find it. Its result
is `not fetched`.

```bash
pytest week-12/day-4/strategy -v
```

### 2. Check your own site

Copy your pages again, with the same `private/scope.json`, so you can compare them:

```bash
python3 -m seolab.live private/scope.json private/after
```

If a URL was not on your list, check it by hand. **Builders**, from `week-12/day-4/build/`:

```bash
python3 delivery.py ../../../private/before ../../../private/after SITE ../../milestone/project/CHANGES.csv
```

**Strategists**: compare both copies, as you did in the practice.

**Everyone** checks by hand:
- Anything marked `content`, `links` or `structured data`
- The **rendered** page, on a phone and a computer
- The **live test** in URL Inspection, if your access allows. Only ask for indexing once,
  and only if the owner agrees
- One page that uses the same template but was not part of your plan

Fill in `milestone/project/DELIVERY.csv`:

| Column | What goes in it |
|---|---|
| `url`, `what` | as they are in `CHANGES.csv` |
| `result` | `delivered` or `not delivered`. For a wrong starting point or a page that was not fetched, find out why, and check it by hand |
| `checked_on` | YYYY-MM-DD |
| `how`, `evidence` | how you checked (four words or more), and what you saw (five or more) |
| `side_effects` | anything else that changed, or `none` after you have looked |

If something harmful changed, **undo it now** and tell the owner. Then check again.

### 3. Write the case study

Write `milestone/project/CASE_STUDY.md`.

```bash
pytest week-12/milestone/project -v
```

**Together, in the live hour:** read each other's "Delivered" section. For every sentence,
ask: *"Could you prove that today?"* If not, move it to "Not known yet".

---

## Predict-then-run

Before you run the practice check, look at `changes.csv` and write down which changes you
think went live. Which one did you get wrong, and why?

---

## Before you close the laptop

Run `git status`, commit, push, fill in the signal log. Then run `ai/editor.md`, and
rehearse twice with `ai/interviewer.md`, with **nothing private** in either one.

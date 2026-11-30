# Day 1 — Read the results page, not just the words

> **By the end of today** you can label the intent of a search from its results page, and
> say when one label is not enough.

---

## Read first

- [ ] Google — [Search Quality Rater Guidelines](https://guidelines.raterhub.com/searchqualityevaluatorguidelines.pdf): sections 12.7 to 12.7.5, user intent · 20 min. Raters use these to judge how well Google's systems work. Their ratings do not set where a page ranks
- [ ] Google — [SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide): the part on the search terms readers might use · 5 min

---

## What you need to know

### Draw this first

Draw one person typing `monstera` with a sick plant beside them, and another typing it
with a bank card in their hand. Draw the page that would help each one. Is it the same
page?

### A search is a job

| Label | The person wants to | Results you might see |
|---|---|---|
| **learn** | find something out | guides, forum pages |
| **buy** | choose or order something | category and product pages |
| **visit** | go to a place | a map, pages about places |
| **go** | reach one particular site | that site's home page first |
| **mixed** | more than one of these | no clear majority |

These are the course's labels. The rater guidelines use *Know*, *Do*, *Website* and
*Visit-in-Person*. Most of our *buy* searches fit their *Do*, but the two sets do not
match exactly. A search can have more than one intent in either system.

### The results are evidence

Results pages show what a search engine currently thinks people want. That is useful, but
it is not proof. It can be wrong, it can change, and it can differ by place and device.

### Today's finding

**Of the 69 recorded searches, five are mixed.** `monstera` has six results about care
and four that sell the plant. `snake plant` splits five and five. One page would be wrong
for about half of the people who search for either. Our limit of 7 out of 10 is a course
choice, not a rule from Google.

---

## Exercises

**Builders**: write `intent.py`.

```bash
pytest week-03/day-1/build -v
```

**Strategists**: fill in `intents.csv`, then write `INTENT_NOTES.md`.

```bash
python3 -m seolab.show_serp "monstera"
pytest week-03/day-1/strategy -v
```

**Together, in the live hour:** the Strategist labels five searches from their words
alone. The Builder runs `label()` on them. Talk about each difference, and decide whether
the label or the rule needs to change.

---

## Predict-then-run

Cover the finding. Is `plant gifts` learn, buy or mixed? Write down your answer and what
you expect to see on its results page.

---

## Before you close the laptop

Commit, push, fill in the signal log.

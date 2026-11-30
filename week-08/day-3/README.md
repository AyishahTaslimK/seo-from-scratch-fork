# Day 3 — Two shops, five versions

> **By the end of today** you can find the shop details that would mislead a customer
> (B), or write two shop pages and honest rules for reviews (S).

---

## Read first

- [ ] Google — [How Google ranks local results](https://support.google.com/business/answer/7091) · 5 min
- [ ] Google — [Business Profile guidelines](https://support.google.com/business/answer/3038177): names and addresses · 8 min
- [ ] Google — [Get more reviews](https://support.google.com/business/answer/3474122) and [Maps content policy](https://support.google.com/contributionpolicy/answer/7400114): fake engagement · 8 min
- [ ] Google — [LocalBusiness markup](https://developers.google.com/search/docs/appearance/structured-data/local-business): required properties · 5 min
- [ ] UK Competition and Markets Authority — [Fake reviews guidance](https://www.gov.uk/government/publications/fake-reviews-cma208): the summary page · 3 min. Other countries have their own laws, and this course does not give legal advice

---

## What you need to know

### Draw this first

Draw the owner in the middle of the page. Around them, draw the website, its markup, the
Business Profile and a directory. Who can change each one? Who checks them?

### What affects local results

Google says that its local results are **mainly based on relevance, distance and
popularity**:

| Factor | In plain words | What you can do |
|---|---|---|
| **Relevance** | how well the shop fits the search | give complete, correct details |
| **Distance** | how far away the shop is | use your real address. You cannot change where people are |
| **Popularity** | how well known it is. The same page calls this prominence, and includes links and reviews | earn it honestly |

**Nobody can ask or pay Google for a better local ranking.**

### The same details, written differently

`0113 496 0123` and `+44 (0)113 496 0123` are the same number. "Rd" and "Road" are the
same street. Make the formats match before you compare, or the real mistakes are hard to
see. Our cleaning only changes "rd" to "road". "St" could mean *street* or *saint*.

### Today's finding

**The listings have 18 differences, but only 4 are real.**

| Shop | Where | Real difference | What could happen |
|---|---|---|---|
| Leeds | profile | name | extra words that Google does not allow |
| Leeds | directory | phone | customers call a wrong number |
| Bristol | markup | hours | people arrive on a day when it is closed |
| Bristol | directory | address | people go to the wrong place |

### A name is not a keyword list

The Business Profile should use the name that customers see on the real shop. Google says
that adding unnecessary information to the name is not allowed, and could get the profile
suspended. Put the category, address and hours in their own fields.

### Reviews

Ask customers in the same way, whatever you think they will say. **Never offer money,
discounts, free goods or anything else in return** for a review, or for changing or
removing one. Do not pressure people to write one while they are in the shop, or ask them
to mention particular things. Never try to stop bad reviews, or ask only people you think
are happy. Staff, owners and other people with a conflict of interest should not
review the business. Your country may have its own laws too, so ask an expert.

### Shop markup

Google requires a `name` and `address` for `LocalBusiness` markup, and says to use the
most specific type that fits. We use `Store`. On your own site, do not add ratings of
your own shop to the markup. Google does not show review stars for those.

---

## Exercises

**Builders**: write `places.py`.

```bash
pytest week-08/day-3/build -v
```

**Strategists**: rewrite `leeds.html` and `bristol.html`, then write `LOCAL_PLAN.md`.

```bash
python3 -m seolab.markup_check /shops/leeds week-08/day-3/strategy/leeds.html
pytest week-08/day-3/strategy -v
```

**Together, in the live hour:** the Builder lists all 18 differences. For each one, the
Strategist says whether a customer would notice. Then run the cleaned check, and talk
about any differences between the two lists.

---

## Predict-then-run

How many of the 18 differences do you think are real? Which one could do the most harm?
Write down both answers.

---

## Before you close the laptop

Commit, push, fill in the signal log.

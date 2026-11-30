# Day 3 — Say where the link goes

> **By the end of today** you can find links that a crawler may not follow and links that
> say nothing (B), or plan ten links that each help a reader (S).

---

## Read first

- [ ] Google — [SEO link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable): all of it · 12 min

---

## What you need to know

### Draw this first

Write down the words "Read more". Draw an arrow to each page that they lead to on
Quillfern. Would you know where you were going?

### A link needs an address

Use `<a href="/pots/self-watering">`. Google says that it can generally only crawl an
`<a>` with an `href`. A script on a `<span>` may work for some visitors, but it is not a
reliable way for crawlers to find a page. It may not work for someone who uses a
keyboard either.

### Link text tells you what is next

Good text says what is on the next page, fits its sentence, and is not too long. "Click
here" and "Read more" say nothing. If the only thing in a link is an image, Google uses
the image's alt text as the link text. If the link is empty, Google may use its title.

Do not force the same keyword into every link. Choose words that suit that reader, and
make sure they are true.

### Today's finding

**Six links or scripts need a look:** four have generic text, one link is empty, and one
only works with a script. "Read more" also leads to two different guides.

**"More plants" leads to two different pages, and the list of generic words does not
include it.** Only comparing every link's text with where it goes finds that one. Some
texts can fairly lead to more than one page, so look at each case.

---

## Exercises

**Builders**: write `anchors.py`.

```bash
pytest week-06/day-3/build -v
```

**Strategists**: fill in `link_plan.csv`, then write `LINK_NOTES.md`.

```bash
pytest week-06/day-3/strategy -v
```

**Together, in the live hour:** the Strategist reads out five links without their
sentences. The Builder guesses where each one goes. Rewrite any that they get wrong.

---

## Predict-then-run

Which will be more common on Quillfern, generic links or links that need a script? Write
down your answer. Then name one unclear link that a list of words would miss.

---

## Before you close the laptop

Add to Project 1. Commit, push, fill in the signal log.

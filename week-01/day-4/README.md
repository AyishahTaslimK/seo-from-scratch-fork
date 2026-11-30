# Day 4 — What the searcher actually sees

> **By the end of today** you can measure what sits above the first text result (B), or
> say what each of six results pages leaves for someone to click (S).

---

## Read first

- [ ] Google — [Visual elements gallery](https://developers.google.com/search/docs/appearance/visual-elements-gallery) · 10 min
- [ ] Google — [AI features and your website](https://developers.google.com/search/docs/appearance/ai-features) · 8 min
- [ ] Search Console Help — [What are impressions, position and clicks?](https://support.google.com/webmasters/answer/7042828): how position is worked out · 10 min

---

## What you need to know

### Draw this first

Draw a phone screen. Sketch what appears for `buy houseplants online`, from the top down,
until you run out of screen. Mark the first ordinary text result, if it fits.

### A results page is built for one search

The blocks depend on the search. A search for a nearby shop may show a map, a search for
something to buy may show products, and a question may show an AI answer. They can also
change with place, device and time, so a note about a live page needs its date.

### Today's finding, and what it does not prove

**On 59 of the course's 69 results pages, something sits above the first text result.**
**These pages are invented.** The finding shows what to measure. It says nothing about how
often this happens on Google, so never quote that number as a fact about search.

### There is more than one "first"

Our lab works out a page's position among the text results, and its place among all the
blocks. **Search Console's position is neither of these.** There, ads take no position,
but other kinds of result usually do if they contain a link that is not just a new
search. It reports the position of your **topmost** link. Say which one you mean.

### AI answers

Google says a page needs nothing extra to appear in AI Overviews or AI Mode, and that the
SEO basics still apply. Getting cited in AI answers is a course of its own, *AEO From
Scratch*. Here, an AI answer is one of the blocks on the page.

---

## Exercises

**Builders**: write `serp.py`.

```bash
pytest week-01/day-4/build -v
```

**Strategists**: fill in `SERP_NOTES.md`. "A live page" asks you to do one real search.

```bash
pytest week-01/day-4/strategy -v
python3 -m seolab.show_serp "monstera care"
```

**Together, in the live hour:** the Builder gives both numbers for Quillfern on
`buy houseplants online`: its position among the text results, and its place among all
the blocks. The Strategist writes one honest sentence about it for the shop's owner.

---

## Predict-then-run

Which of Thursday's six searches will have the most blocks above the first text result?
Write down your reason before you look.

---

## Before you close the laptop

Commit, push, fill in the signal log.

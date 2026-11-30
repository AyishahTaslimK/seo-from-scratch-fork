# Day 1 — Say what the page is

> **By the end of today** you can find titles, headings and descriptions that let a page
> down (B), or write ten titles and descriptions that claim nothing extra (S).

---

## Read first

- [ ] Google — [Influencing title links](https://developers.google.com/search/docs/appearance/title-link) · 12 min
- [ ] Google — [Control your snippets](https://developers.google.com/search/docs/appearance/snippet) · 10 min

---

## What you need to know

### Draw this first

Draw one search result. Label its title link, its web address and its snippet. Next to
each one, write which part of the page it might come from. How much of it do you control?

### You suggest, the search engine chooses

| You write | What may be shown |
|---|---|
| `<title>` | It often becomes the **title link**. Google may use a heading or other text |
| meta description | It may become the **snippet** when it describes the page better than other text. Mostly, the snippet comes from the page's text |

### Write for one page

A good title says what this page is, not just whose it is. Avoid vague words, repeated
words, and the same title on several pages. Google sets no maximum length, but it cuts
off long titles to fit the screen. Our limit of 70 characters is a course limit, to keep
you brief.

### Today's finding

**Of the 42 Quillfern pages in the index, 18 need a look.** All 18 lack a description,
which is worth fixing but often not urgent. The bigger problem is that **five titles
share no word with their page's heading**. Three of them are the same: "Quillfern |
Shop". Counting faults would put the missing descriptions first.

---

## Exercises

**Builders**: write `onpage.py`.

```bash
pytest week-04/day-1/build -v
```

**Strategists**: fill in `titles.csv`, then write `TITLE_NOTES.md`.

```bash
pytest week-04/day-1/strategy -v
```

**Together, in the live hour:** the Builder reads out five titles without saying which
page each one is from. The Strategist guesses. Rewrite any title that they get wrong.

---

## Predict-then-run

Which will be more common, missing descriptions or duplicate titles? Which matters more
to someone choosing a result? Write down both answers before you run anything.

---

## Before you close the laptop

Commit, push, fill in the signal log.

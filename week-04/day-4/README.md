# Day 4 — Old, copied or empty

> **By the end of today** you can find pages to review by their dates, similarity and
> images (B), or decide whether to keep, update, merge or remove 14 pages (S).

---

## Read first

- [ ] Google — [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies): scaled content abuse and doorway abuse · 8 min
- [ ] Google — [Guidance on using generative AI content](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content) · 6 min
- [ ] Google — [Image SEO best practices](https://developers.google.com/search/docs/appearance/google-images): alt text · 5 min
- [ ] W3C — [Decorative images](https://www.w3.org/WAI/tutorials/images/decorative/) · 5 min

---

## What you need to know

### Draw this first

Draw a two-by-two grid, with old and new across the top, and true and untrue down the
side. Put the Christmas and Bristol pages in it. Which part of the grid needs action?

### Four actions

| Action | When |
|---|---|
| **keep** | it is true and useful |
| **update** | it is worth keeping, but something is wrong |
| **merge** | another page should have the useful part. Then redirect to that page |
| **remove** | nothing is worth keeping, and no other page replaces it |

This week you only make the plan. The redirects come later.

### Old does not mean wrong

The Bristol page is from 2022 and still true. The Christmas page is from 2023, and its
order date has passed. Google says that changing a date without really changing the
content will not help a site, and neither will deleting old pages to seem fresh.

### Today's finding

| Pages | Overlap |
|---|---|
| Two versions of the beginners' article | **0.87** |
| Any two of the six city pages | 0.37 |
| Two ordinary product pages | 0.33 |

**A similarity score finds the near-copy, but it barely notices the city pages.** Only the
city's name changes, which breaks up many of the three-word groups. A person can see it in
ten seconds. Making many such pages to rank, without helping readers, risks breaking
Google's **scaled content abuse** policy, however the pages were made. Google also gives
pages that target cities and send visitors to one place as an example of **doorway
abuse**.

### Alt text

Alt text describes an image for people who cannot see it, and Google uses it too. Say
what the image shows, where it helps the page. A list of search words is keyword
stuffing. A purely decorative image should have an *empty* alt, `alt=""`, so that screen
readers can skip it. That is different from having no alt attribute.

### Using AI

Google says that AI can be useful for researching a topic and giving structure to
original content. It also says that AI output can be wrong. So check it all for accuracy
before you publish, including titles, descriptions and alt text. **A person must check every claim against a fact.** Never use AI for
pet-safety facts.

---

## Exercises

**Builders**: write `inventory.py`.

```bash
pytest week-04/day-4/build -v
```

**Strategists**: fill in `content_plan.csv`, then write `CONTENT_PLAN.md`.

```bash
pytest week-04/day-4/strategy -v
```

**Together, in the live hour:** the Builder shows the ten pairs with the highest scores.
The Strategist says which pairs matter, then names a problem the score did not find.

---

## Predict-then-run

Read two of the city pages. Before you run anything, write down how similar you expect
them to score, from 0 to 1.

---

## Before you close the laptop

Commit, push, fill in the signal log.

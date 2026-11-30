# Day 4 — Eleven plants, hundreds of URLs

> **By the end of today** you can count the URLs that filters make and sort the useful
> ones from the rest (B), or write a filter policy with a reason for each choice (S).

---

## Read first

- [ ] Google — [Managing crawling of faceted navigation URLs](https://developers.google.com/crawling/docs/faceted-navigation) · 12 min
- [ ] Google — [Pagination and incremental page loading](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading) · 8 min
- [ ] Google — [URL structure best practices](https://developers.google.com/search/docs/crawling-indexing/url-structure): parameters · 5 min

---

## What you need to know

### Draw this first

Draw two filters with two values each. Write down every choice, including those that use
only one filter. Then add a third filter. How quickly does the list grow?

### The numbers grow fast

Four filters with three values each, where you may leave any of them out, make
4 x 4 x 4 x 4 = 256 choices. Take away the one with no filters, and 255 are left. If
the filters can be in any order, one choice can have many URLs.

### Today's finding

**Eleven plants and four filters make 255 URLs, or 2,712 if the filters can be in any
order.** This is how the 255 compare with our invented list of searches:

| Label | URLs |
|---|---|
| empty: no plants match | 150 |
| too few: one or two plants match | 79 |
| no search: enough plants match, but nobody in our list searches for it | 21 |
| **consider** | **5** |

Even "consider" does not mean "index". `/plants/low-light` already does the job of
`light=low`. And people search for large plants that suit low light, **but no plant
matches**. A page for them would be empty.

Our minimum of three plants is a course choice. A search list is never complete either.
"No search" means that it is not in our list, not that nobody searches for it.

### What to do with them

If a group of plants deserves its own page, give it a normal page with a normal link. If
search engines do not need the filter URLs, Google suggests preventing them from being
crawled. Two ways to do that are robots.txt rules and URL fragments (the part after `#`).
A canonical or `nofollow` can reduce crawling over time, but Google says that they are
usually less effective.

**Check before you block anything.** A rule that is too wide can hide real pages. If
search engines already use some filter URLs, plan that change carefully. A blocked URL
can also stay in results, because crawlers cannot read a `noindex` on it.

If you do want some filter URLs indexed:

- use one fixed order, with no repeated filters
- separate parameters with `&`
- return a 404 for choices with no results, choices that make no sense, and list pages
  that do not exist. Do not redirect them

### Pages 2 and 3 are not copies

Give each page of a list its own URL and **its own canonical**, and join the pages with
normal links. Google no longer uses `rel="next"` and `rel="prev"`.

---

## Exercises

**Builders**: write `facets.py`.

```bash
pytest week-06/day-4/build -v
```

**Strategists**: run `show_filters.py`, then write `FILTER_POLICY.md`.

```bash
cd week-06/day-4/strategy && python3 show_filters.py
```

Then, from the course folder:

```bash
pytest week-06/day-4/strategy -v
```

**Together, in the live hour:** the Builder adds a fifth filter with three values, and
says how many URLs there would be before running anything. The Strategist says which
customers need it, and whether any of its choices needs a page.

---

## Predict-then-run

Cover the finding. How many of the 255 URLs will have no plants at all? Write down your
guess.

---

## Before you close the laptop

Finish Project 1, and record every result. Commit, push, fill in the signal log.

# Day 1 — Four stages, and what a URL really does

> **By the end of today** you can draw the four stages, read a status code, and follow a
> URL through every redirect (B), or name the first stage that lost each of ten pages (S).

---

## Read first

- [ ] Google — [In-depth guide to how Google Search works](https://developers.google.com/search/docs/fundamentals/how-search-works) · 15 min
- [ ] Google — [How HTTP status codes affect Google's crawlers](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes): the 2xx, 3xx, 4xx and 5xx parts · 10 min

---

## What you need to know

### Draw this first

    crawl   ->   index   ->   rank   ->   click
    found        kept         placed       chosen
    and read

On paper, write under each stage one way to lose a page there. Keep the drawing: Friday
starts with it.

### Google says three stages, and we use four

Google describes crawling, indexing and serving. We split **serving** into *rank* (where
the page is placed) and *click* (whether anyone chooses it), because a page at position
14 and a page that nobody clicks at position 2 need different work.

### A URL answers with a status

| Status | Meaning | What happens next |
|---|---|---|
| 200 | Here is a page | It may go on to the index stage. That is never guaranteed |
| 301, 308 | Moved permanently | A sign that the new URL should be the one shown |
| 302, 307 | Moved for now | The old URL may still be the one shown |
| 404, 410 | Not here | No page to read |
| 5xx | The server failed | Crawlers slow down and try again |

A browser follows redirects without telling you. A crawler has to make each request.

### Today's finding

**Quillfern links to 41 of its own URLs, and five do not lead straight to a page.** Three
are errors. One takes three redirects to reach a page. One is a pair of URLs that
redirect to each other forever.

### The first stage is the one that matters

A page can have several faults. Only the first one is stopping it today. Check in order:
found? allowed? status? indexed? position? clicks?

---

## Exercises

**Builders**: write `fetchlog.py`.

```bash
pytest week-01/day-1/build -v
```

**Strategists**: fill in `STAGES.md`. The instructions are at the top of the file.

```bash
pytest week-01/day-1/strategy -v
```

**Together, in the live hour:** the Builder follows `/spring-sale` one hop at a time. The
Strategist decides which of its redirects should be temporary, and why. Then swap: the
Strategist presents one row of the stage table, and the Builder looks for an earlier fault.

---

## Predict-then-run

Before you run anything, write down how many requests it takes to get from `/spring-sale`
to a page, and what each status will be.

---

## Before you close the laptop

Commit, push, fill in the signal log.

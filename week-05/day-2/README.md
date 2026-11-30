# Day 2 — Errors that say they are fine

> **By the end of today** you can tell a real 404, a soft 404, a chain and a loop apart
> (B), and choose the right fix for 20 URLs (S).

---

## Read first

- [ ] Google — [How HTTP status codes affect Google's crawlers](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) · 8 min
- [ ] Google — [Troubleshoot crawling errors](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors): 404s and soft 404s. Google expanded its 404 advice on 27 November 2026 · 10 min
- [ ] Google — [Redirects and Google Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects) · 8 min

---

## What you need to know

### Draw this first

Draw two pages that both say "Sorry, not found". Label one 404 and the other 200. What
does a visitor see on each one? What does a crawler think?

### A 404 is often right

If a page has gone and nothing replaces it, return a **404 or 410**. Stop linking to it,
and take it out of the sitemap. Do not block it in robots.txt, because a crawler needs to
fetch it to see that it has gone. An address that never existed should return a 404 too.

### Soft 404s

A **soft 404** says that there is nothing here, but its status is 200, which means
success. Google also treats a redirect from a removed page to an unrelated one, such as
the home page, as a soft 404. Only redirect when another page really replaces it.

### Redirects

| Use | For |
|---|---|
| **301** or 308 | a permanent move |
| **302** or 307 | a temporary one |

Go straight to the last page. A chain makes crawlers and visitors take extra steps, and a
loop never ends.

### Servers that fail

A 429 or 5xx tells Google's crawlers to slow down. Google keeps pages that are already
indexed for a while, then drops them if the errors go on. Fix the server, and do not
replace the error with a polite 200.

### Today's finding

**Of 69 crawlable URLs, 57 return a useful page straight away.** The other 12 need a
closer look, but not all of them are faults. The trickiest is `/plants/orchid`. It
apologises politely, returns a 200, and **the bench indexes it**.

Our check only looks for four phrases. It would miss "We sold our last one", and could
flag a useful article that uses one of the phrases.

---

## Exercises

**Builders**: copy `fetchlog.py`, then write `statuses.py`.

```bash
pytest week-05/day-2/build -v
```

**Strategists**: fill in `fixes.csv`, then write `STATUS_NOTES.md`.

```bash
cd week-05/day-2/strategy && python3 show_status.py /spring-sale
```

Then, from the course folder:

```bash
pytest week-05/day-2/strategy -v
```

**Together, in the live hour:** the Strategist writes a polite "sold out" page that the
Builder's check would miss. Does that page need a 404 at all? Agree what you would ask
the shop.

---

## Predict-then-run

`/plants/venus` redirects to the home page. What do you think `classify` will say, and
how would Google treat it? Write down both answers.

---

## Before you close the laptop

Commit, push, fill in the signal log.

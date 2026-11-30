# Day 2 — How a page is found

> **By the end of today** you can crawl a site by its links and say how deep each page is
> (B), or compare a site's links, sitemap and files to find its orphan pages (S).

---

## Read first

- [ ] Google — [SEO link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable): "Make your links crawlable" · 8 min
- [ ] Google — [Build and submit a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap): the size limits and the notes on `<lastmod>` · 8 min

---

## What you need to know

### Draw this first

Draw Quillfern's home page in the middle, the pages it links to in a ring around it, and
the pages those link to in a second ring. A page's ring number is its **depth**: the
fewest clicks from the home page. An **orphan** is a page that no page on its own site
links to, so it is in no ring.

### Search engines find pages in two main ways

They follow links from pages they know, and they read sitemaps. There is no master list
of every page on the web. A sitemap can help a page be found; it does not make a search
engine index it.

### A link is an `<a>` with an `href`

Google says it can generally only crawl a link that is an `<a href="...">`. It may try
other kinds, but do not rely on that. `<span onclick="...">` works for a visitor with a
mouse. The bench never follows it.

### Today's finding

**Following links from Quillfern's home page finds 44 URLs, but misses four of its 37
pages.** There are more URLs than pages because sorted lists, redirects and errors have
URLs too. Each of the four missing pages is missing for its own reason, and the bench
found two of them in other ways: one through the sitemap, and one through another
site's link.

### Being blocked is not the same as being missing

A crawler can find a URL that robots.txt stops it from fetching. Google may even show a
blocked URL without having read its page, if other pages link to it. The bench never
does. Week 5 covers this properly.

---

## Exercises

**Builders**: write `crawl.py`. Do not import from `seolab.bench`.

```bash
pytest week-01/day-2/build -v
```

**Strategists**: write `discover.py`, run `show_lists.py`, then write `ORPHANS.md`.

```bash
pytest week-01/day-2/strategy -v
cd week-01/day-2/strategy && python3 show_lists.py
```

**Together, in the live hour:** the Builder says which pages the crawl missed. Before
seeing the Strategist's lists, the Builder guesses how each could still be found. Then
the Strategist decides which of them *should* be found.

---

## Predict-then-run

Which is longer: the list of URLs that Quillfern links to, or its sitemap? Write down one
kind of URL that should be in the first list but not in the second.

---

## Before you close the laptop

Commit, push, fill in the signal log.

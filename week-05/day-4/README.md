# Day 4 — What you list, and what Google says

> **By the end of today** you can compare a sitemap with the pages that can be indexed
> (B), or explain six inspected pages without guessing their causes (S).

---

## Read first

- [ ] Google — [Build and submit a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap): which URLs to include, and `<lastmod>` · 8 min
- [ ] Search Console Help — [Page indexing report](https://support.google.com/webmasters/answer/7440203): the reasons for the six pages · 12 min
- [ ] Search Console Help — [URL Inspection tool](https://support.google.com/webmasters/answer/9012289): the indexed result and the live test · 10 min

---

## What you need to know

### Draw this first

Draw two overlapping circles: pages in the sitemap, and pages that should be indexed.
Put one Quillfern URL in each of the three parts. Which part needs no work?

### What belongs in a sitemap

List the URLs that you want shown in results. That usually means useful pages that
return 200, can be crawled, have no `noindex`, and are their own canonical. A sitemap
helps pages get found. It does not get them indexed.

Google uses `<lastmod>` only if it is consistently accurate, and ignores `<priority>` and
`<changefreq>`. The date should show when the page itself last changed in a way that
matters, not when the file was built. Google does not support a sitemap index inside
another one.

### Don't just delete the line

A URL that "should not be there" has two possible fixes. `/sale` is a redirect, so take
it out. `/plants/peace-lily` is on sale but has a `noindex`, so **fix the page and leave
it in**. Ask what the owner wants first.

### What an inspection can tell you

Some reasons come with proof on the page itself, such as a block or a redirect. Others
only say what happened. "Crawled - currently not indexed" does not say why. Even when
Google chooses a different canonical, it does not give its full reasons.

A **live test** checks the page as it is now. Only the **indexed result** shows which
canonical Google has chosen.

### Today's finding

**Nine of the 32 sitemap entries should not be there as they are, 19 indexed pages are
missing, and every `lastmod` date is the same.** The sitemap check also misses the orchid
soft 404, because the bench indexes that page. You need Tuesday's check as well.

"Missing" does not mean "add it". Some of those 19 are the city pages from week 4, which
should go.

For Strategists: **only three of the six inspected pages show their cause.** The other
three need more evidence.

---

## Exercises

**Builders**: write `sitemaps.py`.

```bash
pytest week-05/day-4/build -v
```

**Strategists**: run `show_inspections.py`, then write `INDEXING_AUDIT.md`.

```bash
cd week-05/day-4/strategy && python3 show_inspections.py
```

Then, from the course folder:

```bash
pytest week-05/day-4/strategy -v
```

**Together, in the live hour:** the Builder lists the nine entries. For each one, the
Strategist chooses: take it out, or fix its page. Compare your reasons.

---

## Predict-then-run

How many of the 19 missing pages do you think should be added? Write down your number,
then use your week 4 plan to check each one.

---

## Before you close the laptop

Commit, push, fill in the signal log.

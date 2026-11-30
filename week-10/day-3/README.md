# Day 3 — Move the whole promise, not just the URL

> **By the end of today** you can test a redirect map (B), or review every redirect and
> write a launch checklist with a way back (S).

---

## Read first

- [ ] Google — [Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) · 25 min
- [ ] Search Console Help — [Change of Address tool](https://support.google.com/webmasters/answer/9370220): when **not** to use it · 5 min
- [ ] GOV.UK — [Mapping and user needs: best practice](https://insidegovuk.blog.gov.uk/2014/07/09/mapping-and-user-needs-best-practice/) · 10 min
- [ ] GDS — [No link left behind](https://gds.blog.gov.uk/2012/10/11/no-link-left-behind/) · 5 min

---

## What you need to know

### Draw this first

Draw one old page and its new page. Write what a visitor wants above the old one. Does
the new page still give it to them? That is the test. The titles are only a clue.

### Four lists, not one

Nobody has one full list of a site's old URLs. Use the **sitemap**, **server logs**,
**Search Console** and **links**. GOV.UK used server logs because they were more reliable
than analytics for finding every URL that people asked for.

### Rules for the map

| Rule | Why |
|---|---|
| Use a permanent redirect (301 or 308) | the move is permanent |
| Go straight to the last page | Googlebot follows up to 10 redirects, but Google says to redirect straight to the final page |
| Choose a page that does the **same job** | a redirect to an irrelevant page, such as the home page, might be treated as a soft 404 |
| Return 404 or 410 when nothing replaces a page | it tells people and search engines the truth |
| Keep redirects for as long as you can, and generally for **at least a year** | Google needs time to move its signals. People's old links last longer |

GOV.UK says the same about its category pages: do not send people there just because
their old page has gone.

**Change of Address** is for moves to another domain. Google says not to use it for moves
within one site, such as Quillfern's new paths.

### Before, during and after

Google suggests moving a small or medium site all at once, and says that larger sites can
move in sections. Rankings may go up and down while Google crawls the site again. For a
medium-sized site, this can take a few weeks or more. Plan your rollback **before** launch:
what would start it, and who decides? It is harder later, because crawlers and browsers
may have already followed and saved the permanent redirects.

### Today's finding

The 26 old paths need a decision, but **the sitemap lists only 19**. Our check finds 10
problems in the map. It asks us to check two matches:

| Old path | New path | Really |
|---|---|---|
| `/guides/low-light-plants` | `/` | wrong |
| `/trade` | `/business-orders` | right: a false alarm |

**It misses two wrong redirects.** The pet-safety guide and the page of easy plants both
go to the main shop page. All three titles say "houseplants", so they share a word. Both
redirects work, and no error appears. Anyone looking for pet-safety advice finds a shop.

---

## Exercises

**Builders**: write `redirectmap.py`.

```bash
pytest week-10/day-3/build -v
```

**Strategists**: fill in `MOVE_REVIEW.csv`, then write `LAUNCH.md`. The log hits cover an
invented year, which is longer than Monday's log.

```bash
pytest week-10/day-3/strategy -v
```

**Together, in the live hour:** the Builder shows the map with no errors left. The
Strategist finds one redirect that works but is still wrong.

---

## Predict-then-run

The check ignores any word that it calls common, but not "houseplants". What would happen
if we ignored "houseplants" too? Which redirects would it start to flag, and would you
trust it then?

---

## Before you close the laptop

Commit, push, fill in the signal log.

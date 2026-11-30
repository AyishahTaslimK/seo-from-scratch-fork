# Day 1 — 212 links, 19 sites

> **By the end of today** you can count links by site and say which are marked (B), or
> read a link profile by hand and explain what its total hides (S).

---

## Read first

- [ ] Google — [Qualify your outbound links](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) · 6 min
- [ ] Search Console Help — [Links report](https://support.google.com/webmasters/answer/9049606) · 8 min

---

## What you need to know

### Draw this first

Draw one circle for each linking site. Make a circle bigger if the site has more links.
Next to each one, write why someone there might have added the link. What if you could
see only the total?

### A link has a reason

| Reason | Example |
|---|---|
| **Earned** | a magazine chose to link to a useful guide |
| **Community** | a forum member shared it |
| **Paid** | an advert or a sponsorship |

In the data, two of these can look the same. A person has to find out why.

### Three labels

| Label | Use it for |
|---|---|
| `rel="sponsored"` | adverts and paid links |
| `rel="ugc"` | links that users add, such as in comments and forum posts |
| `rel="nofollow"` | when the other two do not fit, and the site would rather not be linked with the page |

The site that **gives** the link adds the label. It may be wrong or missing, so it does
not prove whether anyone paid. This week, "followed" only means that a link has none of
the three labels. **It does not show that Google counts the link.**

### Links or sites?

The same footer link on 180 pages gives 180 links from **one** site. Always report both
numbers. Our code takes the last two parts of a site's address. That works for our data,
but it would count all `.co.uk` sites as one. Real tools use the Public Suffix List.

### Today's finding

**The file has 213 rows, with 212 different links from 19 sites. One paid directory has
180 of them: 85%.** A headline of "212 links" hides that. All six of the forum's links are
marked as user content, so none of them is "followed". They still help readers find the
guide.

### No list is complete

Google says that Search Console's links report shows a **sample**. It also does not say
which links have `nofollow`. Other tools have their own lists, so their numbers will
differ.

---

## Exercises

**Builders**: write `backlinks.py`.

```bash
pytest week-09/day-1/build -v
```

**Strategists**: run `show_links.py`, then write `PROFILE.md`.

```bash
cd week-09/day-1/strategy && python3 show_links.py
```

Then, from the course folder:

```bash
pytest week-09/day-1/strategy -v
```

**Together, in the live hour:** the Builder shows only the number of links, then the
number of sites, then the biggest site's share. After each one, the Strategist writes one
sentence for the owner. How does the story change?

---

## Predict-then-run

Site A has 200 links to you and site B has one. What do you know about each site? What
would you need to open or ask to find out more?

---

## Before you close the laptop

Commit, push, fill in the signal log.

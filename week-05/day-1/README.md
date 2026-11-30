# Day 1 — Blocked is not hidden

> **By the end of today** you can read a page's indexing rules and find the ones that no
> crawler can read (B), or match what an owner wants to the right control (S).

---

## Read first

- [ ] Google — [Introduction to robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro): what it is for, and its limits · 8 min
- [ ] Google — [How Google interprets robots.txt](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec): which rule wins, and how errors are handled · 10 min
- [ ] Google — [Block indexing with noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing) · 6 min
- [ ] Google — [Robots meta tag and X-Robots-Tag](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag): named crawlers, and combining with robots.txt · 8 min

---

## What you need to know

### Draw this first

Draw a crawler on its way to a page. Put a gate before the page (robots.txt), and a note
inside it (`noindex`). If the gate is shut, who reads the note?

### Choose from what the owner wants

| The owner says | Use |
|---|---|
| "Only some people may see this" | a **login** |
| "Anyone may see it, but not in results" | **`noindex`**, and let crawlers in |
| "Please don't spend crawling on this" | **robots.txt**. Its URL may still appear in results |
| "It has gone, and nothing replaces it" | a **404 or 410** |
| "It should be found" | remove whatever is in the way |

robots.txt is public, and it is only a request. Listing a secret page there tells people
where to look. Google does not support `noindex` inside robots.txt.

### Rules can be for one crawler

`X-Robots-Tag: googlebot: noindex` is for Googlebot. `otherbot: noindex` is not. `none`
means both `noindex` and `nofollow`.

### When robots.txt itself fails

Google treats most 4xx answers for robots.txt as "there are no rules". A 429 or 5xx is a
server error. For the first 12 hours, Google stops crawling the site. Then, for 30 days,
it uses its last good copy. The full rules, including what it does without a copy, are in
Google's document.

### Today's finding

**Three private pages have a `noindex` that Googlebot is not allowed to read:** `/trade`,
`/wholesale` and `/staging/home`. Someone used both controls to be safe, but one stops
the other from working. Two of these pages need a login, not a search setting.

---

## Exercises

**Builders**: write `directives.py`.

```bash
pytest week-05/day-1/build -v
```

**Strategists**: fill in `BLOCKING.md`.

```bash
python3 -m seolab.bench --web2 page https://quillfern.example/trade
pytest week-05/day-1/strategy -v
```

The bench cannot see a `noindex` on a blocked page, because it obeys robots.txt. An owner
can open the page and look:
`python3 -c "from seolab.fakeweb import web2; print(web2().fetch('https://quillfern.example/trade').text)"`

**Together, in the live hour:** the Strategist reads out a request without naming a
control. The Builder names the control, and what could go wrong with it. Then swap.

---

## Predict-then-run

Python has its own robots.txt reader. The rules are `Disallow: /shop/`, then
`Allow: /shop/pots`. May Googlebot fetch `/shop/pots`? Write down your answer, then
compare these two:

```bash
python3 -c "from seolab.robots import allowed; print(allowed('User-agent: *\nDisallow: /shop/\nAllow: /shop/pots', 'Googlebot', '/shop/pots'))"
```

```bash
python3 -c "from urllib import robotparser as p; r = p.RobotFileParser(); r.parse('User-agent: *\nDisallow: /shop/\nAllow: /shop/pots'.splitlines()); print(r.can_fetch('Googlebot', '/shop/pots'))"
```

The author ran both on 30 November 2026, using Python 3.12. They disagreed. Which one
follows Google's rules?

---

## Before you close the laptop

Commit, push, fill in the signal log.

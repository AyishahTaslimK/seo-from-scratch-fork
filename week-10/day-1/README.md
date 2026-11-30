# Day 1 — Check the address, not the name

> **By the end of today** you can verify Googlebot from a server log (B), or sort 41
> addresses into six groups and explain each one (S).

---

## Read first

- [ ] Google — [Verify requests from Google crawlers and fetchers](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests) · 10 min
- [ ] Google — [Overview of Google crawlers and fetchers](https://developers.google.com/crawling/docs/crawlers-fetchers/overview-google-crawlers): the three types · 10 min
- [ ] GOV.UK — [The art of redirection](https://insidegovuk.blog.gov.uk/2014/02/11/the-art-of-redirection/): "Why we need your log files" · 5 min. It shows why people use logs, which you need on Wednesday

---

## What you need to know

### Draw this first

Draw three boxes: the user agent, the IP address and DNS. Under each, write who can
choose what it says. Which one can any visitor change to whatever they like?

### One line of a log

```
192.0.2.1 - - [02/Nov/2026:00:53:07 +0000] "GET /plants HTTP/1.1" 200 902 "-" "Mozilla/5.0 (compatible; Googlebot/2.1; ...)"
```

It shows the address, time, request, status, size, referrer and **user agent**. The
user agent is text that the visitor sends. Anyone can send Googlebot's.

### Two ways to check

| Way | How |
|---|---|
| **Published ranges** | See if the address is in Google's file of IP ranges. Good for many requests, but your saved copy can be out of date |
| **DNS in both directions** | Reverse DNS turns the address into a name. Check the name's domain. Then use forward DNS to check that the name leads back to the **same** address |

You need both directions, because the owner of an address chooses its reverse DNS name.
Only the owner of `googlebot.com` controls its forward DNS.

### From Google is not the same as Googlebot

Google's three types use different names and ranges. For example, some fetches that
people ask for come from `gae.googleusercontent.com`. Those ignore robots.txt. A visitor
from there is from Google, even if it sends Googlebot's name, but it is not Googlebot.
To verify **Googlebot**, we only accept names that end in `.googlebot.com`.

### Today's finding

| Requests that call themselves Googlebot | 1,760 |
|---|---|
| **Really Googlebot** | **640 (36%)** |
| Found in our saved ranges | 560 |
| Found only by DNS: our file is too old | 80 |
| From another Google service | 150 |

Accepting any Google domain would count 150 requests that are not from Googlebot. Using
only our old file would miss 80 that are. These are invented logs, so another site's
share could be very different.

---

## Exercises

**Builders**: write `verifybot.py`.

```bash
pytest week-10/day-1/build -v
```

**Strategists**: open `seolab/data/week10/hosts.csv` in a spreadsheet, then write `HITS.md`.

```bash
pytest week-10/day-1/strategy -v
```

**Together, in the live hour:** choose one address in each group. Explain the evidence to
someone who wants to "block all the fake ones" today.

---

## Predict-then-run

The address `2001:db8:10::5` has no reverse DNS, but it is in the saved ranges. Will it
count as Googlebot? Write down why, then check.

---

## Before you close the laptop

Commit, push, fill in the signal log.

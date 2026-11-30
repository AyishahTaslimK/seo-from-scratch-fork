# Day 2 — Flags are questions

> **By the end of today** you can flag patterns and count how often the flags are wrong
> (B), or answer six offers, naming the policy for each one you refuse (S).

---

## Read first

- [ ] Google — [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies): link spam, site reputation and expired domain abuse · 15 min
- [ ] Search Console Help — [Manual actions: unnatural links to your site](https://support.google.com/webmasters/answer/9044175) · 5 min
- [ ] Search Console Help — [Disavow links to your site](https://support.google.com/webmasters/answer/2648487): step 0 · 5 min
- [ ] UK Advertising Standards Authority — [Recognising ads: social media and influencer marketing](https://www.asa.org.uk/advice-online/recognising-ads-social-media.html) · 5 min. This is UK guidance. Other countries have their own rules, and this course does not give legal advice

---

## What you need to know

### Draw this first

Draw a two-by-two grid: *flagged* and *not flagged* across the top, and *problem* and
*fine* down the side. Which box would a report show? Which two boxes hold its mistakes?

### Three policies

| Policy | In plain words |
|---|---|
| **Link spam** | links made mainly to affect rankings. Examples include paying, trading goods or exchanging too many links |
| **Site reputation** | other people's content on a site, mainly to use that site's ranking signals |
| **Expired domain abuse** | an old name bought mainly to rank pages that give people little or no value |

Google says that buying and selling links is a normal part of advertising and
sponsorship, **if the links are marked `nofollow` or `sponsored`**. People must also know
what they are looking at. A label in the HTML does not tell readers that someone was paid
or got something free.

Content from someone else does not break the site reputation policy just by being there.
It depends **why** it is there. Where the searcher is also matters:

| Searcher | What Google may do |
|---|---|
| Outside the European Economic Area (EEA) | the pages may get a manual action |
| In the EEA | the pages may be treated as separate from the main site, without that manual action affecting them |

We checked this on 30 November 2026. Google adjusted how it applies the policy in the
EEA, so read today's page.

### Today's finding

| Ten flagged sites, and one that was missed | Sites |
|---|---|
| Real problems | 5 |
| **False alarms** | **5** |
| **Missed** | **1** |

The false alarms are school blogs. Five classes did the same project, so their links have
the same words and the same date. The site we missed was paid for a link with natural
words. **A flag shows a pattern. It does not show who paid, or why.**

Our sales words and limits are course choices, not Google's. The judgements are also
invented, so "half are false alarms" says nothing about other sites.

### Disavow is not spring cleaning

Google calls its disavow tool an advanced feature, and says that using it wrongly can
harm how your site does in Search. Most sites do not need it. Google says to use it only
if **both** are true:

1. a considerable number of spammy, artificial or low-quality links point to your site
2. they have caused a manual action, or probably will

Try to get those links removed first. This course never makes a disavow file.

---

## Exercises

**Builders**: copy `backlinks.py`, then write `linkrisk.py`.

```bash
pytest week-09/day-2/build -v
```

**Strategists**: read `seolab/data/week9/offers.json`, then write `REFUSALS.md`.

```bash
cd week-09/day-2/strategy && python3 show_links.py schoolblogs
```

Then, from the course folder:

```bash
pytest week-09/day-2/strategy -v
```

**Together, in the live hour:** the Builder shows three flags, with their reasons. The
Strategist decides what to open or ask before calling any of them a problem. Then show
what the person found.

---

## Predict-then-run

Five small sites link to the same page, with the same words, on the same day. Write down
one dishonest reason and one innocent one. What evidence would tell them apart?

---

## Before you close the laptop

Commit, push, fill in the signal log.

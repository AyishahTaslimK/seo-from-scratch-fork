# Day 4 — Fix your own pages first

> **By the end of today** you can find links to pages that do not work and choose an
> action for each one (B), or choose ten prospects and write three drafts that ask for
> nothing in return (S). **Nothing is sent.**

---

## Read first

- [ ] BBC — [Guidance: links and feeds](https://www.bbc.co.uk/editorialguidelines/guidance/links-and-feeds): links to external sites · 5 min
- [ ] Google — [Troubleshoot crawling errors](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors): removed pages and their replacements · 5 min

---

## What you need to know

### Draw this first

Draw an arrow from another site to each of your broken pages. Colour the arrows that you
can fix yourself. For the rest, who would have to decide, and what would help them?

### Choose the right fix

| What you find | What to do |
|---|---|
| A server error | fix the server. A redirect would only hide it |
| A redirect to the wrong page | send it to the real replacement |
| A 404 or 410 with a real replacement | add a redirect |
| A 404 or 410 with no replacement | **ask a person** |

You can do the first three without contacting anyone. Never send people to the home page
just to keep a link.

### Today's finding

| Broken page | Sites linking to it | Action |
|---|---|---|
| `/guides/watering-chart` | **3** | **ask a person** |
| `/old-leeds-shop` | 1 | add a redirect |
| `/plants/calathea` | 1 | fix the server |
| `/pots/blue` | 1 | fix the redirect |
| `/winter-show` | 1 | ask a person |

**The page with the most linking sites has nothing to replace it.** A redirect would
mislead the people who wanted the chart. Ask whether it should come back, and use
Wednesday's work to decide. We count sites, so a site with two links to the chart
counts once. The link to `/winter-show` is marked as sponsored, and the show has ended.

### A message that respects the reader

Before anyone could send a message, the owner would have to approve it. Someone would
also have to check the facts, the names and the law, including privacy and marketing
rules. A good draft:

- names the exact page, and what its readers might gain
- says only what is true today, and uses `[brackets]` for anything unknown
- makes it easy to say no
- **offers nothing for a link**, does not choose its words, and does not ask for a
  followed link

Our test looks for many phrases that offer something or try to control a link. **It
cannot catch them all, so a person must read every draft.**

**Do not send these drafts.** The sites are invented. Contacting real people is not part
of this course, not even in week 12.

---

## Exercises

**Builders**: copy `backlinks.py`, then write `reclaim.py`.

```bash
pytest week-09/day-4/build -v
```

**Strategists**: fill in `prospects.csv`, then write `OUTREACH.md`.

```bash
cd week-09/day-4/strategy && python3 show_targets.py
```

Then, from the course folder:

```bash
pytest week-09/day-4/strategy -v
```

**Together, in the live hour:** the Strategist reads out a draft. The Builder plays a
busy editor, and stops them at the first sentence that gives their readers nothing.
Rewrite that sentence.

---

## Predict-then-run

Three sites link to a page that you removed. Give one reason to bring it back, one reason
not to, and a question that would help you decide.

---

## Before you close the laptop

Commit, push, fill in the signal log.

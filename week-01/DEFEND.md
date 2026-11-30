# Week 1 — Friday defence

Forty minutes. It starts with a drawing, then a page the student has not seen.

---

## Phase 0 — Draw (5 min)

From memory, the student draws the four stages and puts each of these where it belongs:
a 503, a `noindex`, a canonical to another page, a page at position 14, and a page at
position 2 with few clicks. Then give them a list with one new URL, such as
`/catalogue` (Builders run `stage_report.py` on it; Strategists use `seolab.bench`).

## Phase 1 — Explain (10 min)

1. *"Google describes three stages. Why do we use four?"* — crawling and indexing match.
   We split Google's "serving" into rank and click, because they need different fixes.
2. *"`/spring-sale` ends at a 200. Why do we say that URL is lost?"* — the URL itself
   never ranks; the page it leads to does. Three hops also waste requests and time.
3. *"A page is blocked and has a bad title. What do you fix first, and what would the
   other fix have changed?"* — the block. The title fix changes nothing until the page
   can be read. This is the best question of the week.
4. *"Why can `/trade` be found if nothing on Quillfern links to it?"* — another site
   links to it. Your own crawl cannot see other people's links.
5. *"The bench puts this page first. What does that tell the client about Google?"* —
   nothing. It explains this page under the bench's rules, some of them invented.

## Phase 2 — Mutate (10 min)

- *"Treat any redirect chain of two or more hops as its own reason."* Builders: which line
  in `diagnose`, and why it goes before the general redirect check. Strategists: which
  rows change, and what evidence separates one hop from three.
- *"Now a page needs 1,000 impressions before we call it a click problem."* Which of the
  22 pages change? (None: the two click pages have 4,200 and 1,300.) What might a higher
  limit hide?

## Phase 3 — Debug (10 min)

| Seed | Break | Probes |
|---|---|---|
| Easy | `follow` does not join a relative `location` to the current URL | Status 0 for "/sale": can they read the list of hops? |
| Medium | `crawl` checks robots.txt with the path but without the query string | Ask for a rule, such as `Disallow: /*?sort=`, that it would miss |
| Medium | `diagnose` checks `indexed` before `noindex` | Every index fault becomes "too little text" |
| Nasty | `crawl` uses `queue.pop()` instead of `queue.popleft()` | It raises no error and finds the same 44 URLs. Only two depths are wrong: `/plants/zz-plant` (4, not 2) and `/plants/low-light` (3, not 2) |

**Strategists** debug a stage map. Change one row so that its evidence is true but belongs
to a later stage: for example, `/trade` as *index*, because "it has noindex in its HTML".
It does, but a crawler that is blocked never reads that tag.

The **Nasty** one: a depth-first crawl returns the right pages with the wrong distances.
A URL count cannot catch that. Only checking a depth by hand can.

---

## Scoring

| Phase | 5 | 3 | 1 |
|---|---|---|---|
| **Draw** | Every item placed; explains the split of "serving" | One misplaced, then corrected | Places `noindex` at crawl, or low clicks at rank |
| **Explain** | Keeps bench results and Google claims apart without being asked | Does it when asked | Uses the bench to predict Google |
| **Mutate** | Names each change before making it | Gets there | Cannot place the change |
| **Debug** | Suspects the silent one, or notices that the evidence belongs to another stage | Finds it | Guesses |

A pass is at least 3 in every phase.

---

## Instructor: framing week 2

> **You can now say where a page was lost. You cannot yet say whether anything got
> better.** Next week, Quillfern's clicks rise by over a third. Its position gets better
> in one calculation and much worse in another. You will work out what happened.

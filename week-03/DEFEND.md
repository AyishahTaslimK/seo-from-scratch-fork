# Week 3 — Friday defence

Forty minutes. It starts with a search the student has not seen.

---

## Phase 0 — Live (5 min)

The instructor names a real search from the student's own field. The student guesses the
intent, opens the live results page, and gives evidence from it. They state the date,
place and device, and what might differ for someone else. Changing their mind because
of the evidence scores well.

## Phase 1 — Explain (10 min)

1. *"Why read intent from the results and not from the words?"* — "plant gifts" looks
   like shopping, but its page is split, with six results that sell and four guides. The
   results are evidence of what the search engine thinks people want. They are not proof.
2. *"The map shows five gaps. How many new pages would you write?"* — two, "snake plant
   care" and "plant gifts". Two others already have pages that were lost at crawl. One
   needs safety facts first. This is the best question of the week.
3. *"Shared results scored 17 right and 0 wrong. Does that prove it is the better
   method?"* — no. The course generated these results pages from the planted tasks, so
   the method had an advantage. There are also only 36 pairs. Taking the searches in
   alphabetical order scores 18 and 0, and that one extra pair is not evidence either.
4. *"Two pages appear for low-light searches. Is that a problem?"* — not always. One
   helps people choose and the other sells. Pages compete when they do the same job.
5. *"Why not put the groups in order of volume?"* — most have the same range. Volume also
   says nothing about value, work or how well the page fits.

## Phase 2 — Mutate (10 min)

- *"Count a page as competing only if it has at least 20% of the impressions."* Which
  argument changes? What happens to `/blog/best-easy-plants`? (It drops out: 431 of
  2,156 impressions is 19.99%.) What does that say about strict limits?
- *"Call a search clear at 6 results out of 10."* Which of the five mixed searches stay
  mixed? (Only "snake plant", which is 5 and 5.) What would that do to the `monstera` page?

## Phase 3 — Debug (10 min)

| Seed | Break | Probes |
|---|---|---|
| Easy | `clean` makes text lower case but keeps its punctuation | "plant pots?" and "plant pots" stay separate keywords |
| Medium | `label` uses `>` where it needs `>=` | Searches with exactly 7 results out of 10 become mixed |
| Medium | `shared_results` compares sites, not full URLs | Everything falls into just two groups |
| Nasty | `cluster` compares each search with every member of a group, not just its head | It raises no error, and scores 18 right and 0 wrong, which is **better** than the correct code |

**Strategists** debug a map row: *"how to repot a houseplant, learn,
/guides/how-to-repot, new, no page was shown"*. Every cell looks reasonable, but the page
already exists at `/guides/repotting`.

The **Nasty** one: the code's score goes up, so it looks like an improvement. In fact,
"plants for cats and low light" has joined the pet-safe group, and the low-light need is
lost. None of the 36 pairs includes that search. A score can only check what someone
thought to judge.

---

## Scoring

| Phase | 5 | 3 | 1 |
|---|---|---|---|
| **Live** | Changes their guess when the evidence says so, and gives its limits | Reads the page correctly | Defends the first guess |
| **Explain** | Looks for lost pages without being asked | Does so after a hint | Would write five new pages |
| **Mutate** | Names each line or row and what it changes | Gets there | Cannot place the change |
| **Debug** | Reads the groups as well as the score | Finds it | Trusts the higher score |

A pass is at least 3 in every phase.

---

## Instructor: framing week 4

> **Each page now has a job. Most of them do it badly.** Next week you rewrite them,
> using only facts the business can support. A page stuffed with keywords will win on
> the bench, and you will have to explain why nobody should publish it.

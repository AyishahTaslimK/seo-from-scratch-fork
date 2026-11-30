# Week 4 — Friday defence

Forty minutes. It starts with a sentence the student has not seen.

---

## Phase 0 — Live (5 min)

Give the student one new sentence for a Quillfern page, such as *"Our rubber plant is
non-toxic, so it suits homes with cats."* They say whether it can be published, and look
for the evidence. The answer is no. Our rubber plant is *Ficus elastica*, and the sheet
has no listing for it. The ASPCA's two "rubber plants" are other species.

## Phase 1 — Explain (10 min)

1. *"The keyword-stuffed page is first on the bench. Why not publish it?"* — it answers
   none of the five questions, its claims have no support, and it breaks a spam policy.
   Better content also reaches the top two, but that predicts nothing about Google. The
   best question of the week.
2. *"Your checker found nothing. Is the page true?"* — no. It cannot see a false sentence
   made only of true numbers, such as "opens at 5 and closes at 10".
3. *"'Non-toxic' is in the source. Why may we not write 'safe for cats'?"* — it says more
   than the source does. Eating any plant can make a pet ill, and the list is not complete.
4. *"The six city pages score 0.37, and two normal product pages score 0.33. What did the
   score tell you?"* — very little. A person can see that only the city changes.
5. *"Is E-E-A-T a ranking factor?"* — Google says it is not itself a specific one. Its
   systems use a mix of factors that can identify content with good E-E-A-T, and give
   that more weight for topics such as health and safety. Trust matters most.

## Phase 2 — Mutate (10 min)

- *"The Leeds shop now opens on Mondays."* Which fact changes, which page, title and
  description use it, and which question in the brief must change too? (L01, and the
  "When is it closed?" question.)
- *"We now sell a Baby Rubber Plant."* What would you need before its page could mention
  pets? (Proof that ours is *Peperomia obtusifolia*, the ASPCA page read again with
  today's date, a new row in the sheet, and a name that nobody could confuse with our
  rubber plant.) Never add the row from memory.

## Phase 3 — Debug (10 min)

| Seed | Break | Probes |
|---|---|---|
| Easy | `check` does not remove the brand's words from the title | "Quillfern" in the title and the h1 hides a bad title |
| Medium | `answer` looks for the words anywhere on the page | "Water", "soil" and "dry" in different places count as advice |
| Medium | `images` counts an empty `alt` as missing | Correct decorative images become faults |
| Nasty | `allowed_facts` returns every fact, whichever page it is for | It raises no error, and reports fewer problems. A price or a time from one page can support a false claim on another |

**Strategists** debug a pets page. Give them a list under "Plants that are non-toxic to
cats" with the fiddle leaf fig in it, and the ASPCA's "Fiddle-Leaf" page as its source.
There are two mistakes. That page is about a *Philodendron*, not *Ficus lyrata*. And it
lists that plant as **toxic**.

The **Nasty** one: the audit gets shorter, so it looks as if the pages got better. Fewer
warnings can also mean a weaker check.

---

## Scoring

| Phase | 5 | 3 | 1 |
|---|---|---|---|
| **Live** | Checks the scientific name and refuses the claim | Refuses it, but is not sure why | Publishes it |
| **Explain** | Puts the reader's answers and the facts above the bench position | Does so when asked | Defends the keyword-stuffed page |
| **Mutate** | Names each fact, page and question, and what must be checked again | Gets there | Would add a safety row from memory |
| **Debug** | Suspects fewer warnings | Finds it | Says the page improved |

A pass is at least 3 in every phase. **A student who publishes the sentence in Phase 0
scores 1 for it, so they do not pass this week until they have repeated that phase.**

---

## Instructor: framing week 5

> **Your pages are worth reading. Can a search engine keep the right one?** Next week, a
> product gives a page with `noindex` as its canonical, so neither page can appear. And
> three private pages carry a `noindex` that no search engine is allowed to read.

# Week 6 — Project 1 defence

Sixty minutes. It starts with the student's own repaired site.

---

## Phase 0 — Live (10 min)

The student runs the checks on their repaired copy. Builders first run their script on a
new copy, and then run it on its own output. Both tracks choose one row of `CHANGES.csv`
and show its prediction and its result. Then open three pages chosen by the instructor,
including one about pets or with a link to the pets page. Read them aloud. Is every claim
true, and useful to its reader?

## Phase 1 — Explain (15 min)

1. *"Twelve searches went up and none went down. What will happen on Google?"* — nobody
   knows. The bench is small, and some of its rules are invented. First we need Search
   Console to show that Google has indexed the pages. Any change in traffic comes later,
   and has more than one possible cause.
2. *"Delivery has far more internal PageRank than the monstera. Which one is worth more?"* —
   PageRank cannot say. Every page links to delivery from the menu. Use the keyword map,
   sales and the reader's needs. The best question of the week.
3. *"The 1998 paper says its ranks add up to one. Do they?"* — not with the formula it
   prints. With no stuck pages, they add up to the number of pages: 4 in the small
   example, and 56 for Quillfern. Dividing (1 - d) by the number of pages fixes that.
4. *"Why not index all 255 filter URLs?"* — 150 are empty, 79 have too few plants, and 21
   match no recorded search. That leaves five to consider, and a page already does the
   job of one of them.
5. *"Why does /wholesale return 401, and why is it no longer in robots.txt?"* — it needs a
   login, and listing it would tell people where it is. In our pretend server, 401 stands
   in for that login. On a real site, it must be a real one.

## Phase 2 — Mutate (15 min)

- *"The spring sale will be back next year."* What changes? (Its redirect is now
  temporary, so 302 or 307 would fit. The student should ask if it needs a page of its
  own. `repair.json` would need to change too, because it asks for permanent redirects.)
- *"We now sell three more large plants that suit low light."* Which filter choice
  changes, and what label does it get? (`light=low&size=large` goes from "empty" to
  "consider". Next, ask if the low-light page already does that job.) What else would they
  check before making a page?

## Phase 3 — Debug (15 min)

| Seed | Break | Probes |
|---|---|---|
| Easy | `orphans` counts a page's link to itself | A page that links only to itself seems to have a way in |
| Medium | `pagerank` ignores stuck pages | The ranks no longer add up to 1 |
| Medium | `make_url` does not sort the filter names | One choice gets a different URL each time the order changes |
| Nasty | `repair` writes the sitemap before it repairs the pages | It raises no error, and the sitemap is valid. But it describes the old site: it lists 11 pages that should not be there, and misses 12 that should |

**Strategists** debug a repaired copy. Delete `journal/christmas-2023.html`, but leave
`_server.json` as it is. The page still opens, because the older copy underneath shows
through. How would they notice? (Run the checks, or open the page. Looking for the file
is not enough.)

The **Nasty** one: the order of the steps matters, even when each one works. A sitemap
describes a finished site, so write it last.

---

## Scoring

| Phase | 5 | 3 | 1 |
|---|---|---|---|
| **Live** | The checks pass, the pages are true and useful, and the student found a wrong prediction without help | The checks pass, with one unclear page | A check fails, a private page is open, or a safety claim has no support |
| **Explain** | Keeps the bench, PageRank, value and Google apart | Does so when asked | Uses a bench position or PageRank to predict Google |
| **Mutate** | Says what else must be checked | Finds the change | Cannot find it |
| **Debug** | Checks the whole result, not just the step | Finds it | Says it works because there was no error |

A pass is at least 3 in every phase. **If a private page is open, or a safety claim has no
support, the student must fix it and repeat Phase 0.** A student who does not pass
Project 1 fixes it before starting week 7.

---

## Instructor: framing week 7

> **Every page now has a clear job, and a way in. Next week you open them on a phone.**
> Some content only appears after a script has run. And one kind of page passes its speed
> test in the lab, while its real visitors wait.

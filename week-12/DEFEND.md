# Week 12 — Friday defence: Project 3

Sixty minutes: 40 for the defence, and 20 for the mock interview. Only open private
evidence if the owner has agreed to it. Never record it.

---

## Phase 0 — Live (5 min)

The instructor chooses one change. The student shows its permission, its values before
and after, and its way back. Then they say what else they checked. **If nothing is live,
use a change request or Harbour Loaf.** Do not publish anything during the defence.

## Phase 1 — Explain (10 min)

1. *"What did you deliver?"* — only what they can prove is live.
2. *"Did it work?"* — "It is live, but I cannot know its effect on Search yet." They give
   the re-measure date, and say that a rise would still not prove the cause. The best
   question of the week.
3. *"Which finding did you reject, and why?"* — they name the tool's result, and what they
   saw when they checked by hand.
4. *"URL Inspection says that the live page can be indexed. So is it indexed?"* — no. The
   live test shows what Google can get now. The indexed result shows what it saved. Neither
   promises that people will see it in results.
5. *"What did you leave out of the case study, and why?"* — private names, numbers,
   searches and contacts. They explain how they kept them out of git and AI chats.

## Phase 2 — Mutate (10 min)

- *"The owner asks you to promise 20% more clicks."* What do you say? (You cannot promise
  it. Offer the checks you can do, the re-measure date, and what a control group would
  add.)
- *"One more change goes live tomorrow on the same page."* What do you do? (Agree it,
  save the old version, check the whole page again, write it down, and move the
  re-measure date. The two changes will be harder to tell apart.)

## Phase 3 — Debug (15 min)

| Seed | Break | Probes |
|---|---|---|
| Easy | `signals` reads robots rules only from the HTML | A `noindex` in the header is invisible |
| Medium | `result` returns "not delivered" for a page that was not fetched | Something unknown is reported as a failure |
| Medium | `result` does not check the starting value | It says "delivered" when the page was already like that |
| Nasty | `side_effects` uses the planned changes for **every** page | It raises no error, and every result is correct. But another page has a planned `robots` change, so the new `noindex` on `/bread` is hidden. The report says that the title was delivered, with no side effects |

**Strategists** debug this claim: *"Delivered: we fixed the title, so rankings will rise
and Google has indexed the new version. We checked the title, and it worked."* There are
at least four mistakes. (It promises a ranking. "Google has indexed it" needs evidence.
Both belong in "Not known yet". It did not check what else changed, and gives no URL or
date.)

The **Nasty** one: the report is true for each planned change, but a page has gone from
working to hidden. The check must compare every signal on that page with the plan **for
that page**.

## Phase 4 — Mock interview (20 min)

Use a short version of `ai/interviewer.md`, with no private details:

| Part | Time |
|---|---|
| A site they have not seen. Give evidence only when they ask for it | 8 min |
| A result that looks good but has a hidden problem | 6 min |
| What they would do with half the time, and one finding in a minute with no SEO terms | 6 min |

---

## Scoring

| Phase | 5 | 3 | 1 |
|---|---|---|---|
| **Live** | Shows the permission, change, way back and other checks | Shows them after a hint | Cannot prove one of them |
| **Explain** | Separates delivered, not known and private without being asked | Does it when asked | Promises a Search result |
| **Mutate** | Protects the owner, and changes the plan and the date | Finds one of them | Agrees to a promise or a rushed change |
| **Debug** | Compares the whole page with its own plan | Finds it | Trusts "delivered" |
| **Interview** | Asks for evidence in a sensible order, and says what is unknown | Does it after a push | Guesses a cause, or promises a result |

A pass is at least 3 in every phase, **and** a pass for Project 3. Working without
permission, or private data in the repo, does not pass.

---

## Instructor: closing the course

> **Twelve weeks ago, you might have started with a keyword. Now you start by finding
> where a page is lost.** You need evidence, a small change you can undo, and an honest
> line between what you did and what it caused. Your last job is on the date that you
> booked.

# Week 5 — Friday defence

Forty minutes. It starts with a request from the owner.

---

## Phase 0 — Live (5 min)

Say: *"We put our staff rota online. Please make sure nobody can find it."* The student
asks questions before choosing a control. Who may see it? Has it been shared already?
Private means a login, and they should say why neither robots.txt nor `noindex` is
enough. They should also say what they would do today: take it offline.

## Phase 1 — Explain (10 min)

1. *"/trade is blocked and has a noindex. Why not keep both, to be safe?"* — the block
   stops a crawler from reading the noindex, and its URL could still appear. The best
   question of the week.
2. *"The bench indexes /plants/orchid. Your report says it is failing. Which is right?"* —
   the page says that it has gone, so it should return a 404. The bench only counts
   words. Your check looks for set phrases, so it can also be wrong.
3. *"A canonical names another page. What must be true of that page?"* — it should be a
   real match that can be fetched, with no redirect, error or noindex, and not name
   another page itself. Even then, Google may choose a different URL.
4. *"The owner set Google-Extended. Are their pages now out of AI Overviews?"* — no. That
   is the Search generative AI control. Google-Extended is for certain other Google AI
   products, and it is not a ranking signal in Search.
5. *"'Crawled - currently not indexed'. What is wrong with the page?"* — the message does
   not say. It may be nothing. Suggest a cause, and say how you would check it.

## Phase 2 — Mutate (10 min)

- *"The peace lily is sold out until spring."* Should it get a noindex or a 404? (Neither.
  It is coming back, so keep the page, say when, and let people find it.) What would
  change if it were never coming back?
- *"The server sends `X-Robots-Tag: otherbot: noindex` on the care sheet."* Is it still
  kept out of Google? (No. The rule is for another crawler.) Builders show where the
  code decides this. Strategists say what they would change.

## Phase 3 — Debug (10 min)

| Seed | Break | Probes |
|---|---|---|
| Easy | `classify` treats 429 as "other error" | What does Google do when it gets a 429? |
| Medium | `header_rules` ignores the crawler's name | A rule for `otherbot` removes pages from Google in your report |
| Medium | `reason` checks `duplicate_of` before `noindex` | A page with both faults gets the wrong first reason |
| Nasty | `problem` returns None as soon as it finds a target with status 200 | It raises no error. The report gets shorter, and a canonical to a `noindex` page looks fine |

**Strategists** debug an audit. Priority 1 is *"Update the sitemap"*, priority 9 is *"Add
noindex to /wholesale"*, and the two pages blocked by `/guides/re` have separate rows.
There are three mistakes: the order, the control, and one cause counted twice.

The **Nasty** one: most targets return 200, so a status check seems to be enough. But a
page that returns 200 can still say "do not show me".

---

## Scoring

| Phase | 5 | 3 | 1 |
|---|---|---|---|
| **Live** | Asks who may see it, acts today, and requires a login | Chooses a login after a hint | Uses robots.txt or `noindex` |
| **Explain** | Keeps a rule, a signal and a guess apart | Does so when asked | Calls a canonical a command |
| **Mutate** | Starts from what the owner wants | Gets there | Deletes or hides the page |
| **Debug** | Checks what a 200 page says | Finds it | Trusts the status |

A pass is at least 3 in every phase. **A student who uses robots.txt or `noindex` for a
private page must repeat Phase 0.**

---

## Instructor: framing week 6

> **You know what is wrong with every URL. Next week you fix it.** You also find that a
> few filters on 11 plants can make hundreds of URLs, most of them useless. Project 1
> checks every change, including whether you broke something that worked.

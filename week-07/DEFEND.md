# Week 7 — Friday defence

Forty minutes. It starts with eight numbers the student has not seen.

---

## Phase 0 — Live (5 min)

Give the student eight LCPs, in any order, such as 1,000, 1,100, 1,200, 1,300, 1,400,
2,900, 3,000 and 3,100 ms. By hand, they work out the average (1,875) and the p75 (the
6th value, 2,900), give each a rating, and say which one to report and why.

## Phase 1 — Explain (10 min)

1. *"The average LCP on product pages is 2,420 ms. Why does that template fail?"* — its
   p75 is 3,904 ms. About a third of the loads are very slow, and the fast ones hide them
   in the average. The best question of the week.
2. *"The laptop test took 1,480 ms. Was it wrong?"* — no. It was one test on a fast
   machine. Field data shows what visitors get. A lab test that is more like their visits
   can help find out why.
3. *"A script removes the ZZ plant's noindex. Why is that not enough?"* — Google may not
   render a page when it finds a noindex, so it may never run that script. The server
   should not send the noindex.
4. *"The watering guide's sections are closed on phones. What have we lost?"* — nothing.
   They are in the HTML. The four plants behind "Show more" are different, because they
   only arrive after a tap.
5. *"The gift page's lab run takes 3,650 ms. Do we fix it first?"* — not on this evidence.
   It has only 14 loads. Its slow first response (TTFB) is worth checking, but first we
   need to know more about its real visits.

## Phase 2 — Mutate (10 min)

- *"The product image now starts loading at 850 ms, and takes as long as before."* If
  nothing else changes, what is the new LCP? (780 + 70 + 1,250 + 250 = 2,350 ms.) Is it
  good? (Yes, in this lab run.) What do we still not know? (What real visitors will get.)
- *"Phones must also show everything that the desktop page shows for the category page."*
  What is missing today, and what must be in the HTML without a tap?

## Phase 3 — Debug (10 min)

| Seed | Break | Probes |
|---|---|---|
| Easy | `rating` uses `<` for the good limit | 2,500 ms exactly becomes "needs improvement" |
| Medium | `groups` puts phones and computers together | Fast computers hide slow phones |
| Medium | `first_fix` does not stop when LCP is already good | It gives people work that is not needed |
| Nasty | `verdict` uses the average in place of the p75 | It raises no error, and product pages on phones pass |

**Strategists** debug this report: *"Our test took 1.5 seconds, so the product page is
fast. Remove the image to fix the category page's INP. Our rankings will improve."* Each
sentence makes a mistake.

The **Nasty** one: the average is a real number from real data, and it gives a believable
"good". The problem is what it leaves out: the people who waited.

---

## Scoring

| Phase | 5 | 3 | 1 |
|---|---|---|---|
| **Live** | Both numbers are right, and they explain who the average hides | One slip, then corrected | Reports the average |
| **Explain** | Keeps field data, lab data and guesses apart | Does so when asked | Treats one lab test as what visitors get |
| **Mutate** | Changes the right part, and says what is still unknown | Gets there | Cannot rebuild the LCP |
| **Debug** | Asks who a "good" number leaves out | Finds it | Trusts the pass |

A pass is at least 3 in every phase.

---

## Instructor: framing week 8

> **The page now reaches people and crawlers. Next, describe it in a way that machines can
> read.** One product's markup has every field that Google requires, and the wrong price.
> And a set of language tags looks right until you check who links back.

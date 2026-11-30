# Week 8 — Friday defence

Forty minutes. It starts with a page the student has not seen.

---

## Phase 0 — Live (5 min)

Show a product page that says £30, next to Product markup with every required field and a
price of 25. Ask: *"Our validator passed it. Can we publish?"* The student compares each
value with the page, finds the price, and asks which one is right. They do not change
either one until they know.

## Phase 1 — Explain (10 min)

1. *"What does complete markup prove?"* — that the required fields are there. It does not
   prove that they are true or match the page, or that Google will show a rich result.
2. *"The three monstera pages each pass. Why does one pair not work?"* — the US page
   points to the German page, and the German page does not point back. Google ignores the
   tags between two pages that do not point to each other. The best question of the week.
3. *"The shop shows its own 4.8 rating. Why can't its markup get stars?"* — Google does
   not show review stars for a local business's reviews of itself on its own site.
   **The aloe has a different problem:** visitors cannot see its rating.
4. *"There are 18 differences between our shop listings. How many should we fix?"* —
   four. The other 14 are the same details, written in different ways.
5. *"Can we pay Google to move our shop up the local results?"* — no. Google says that
   nobody can ask or pay for a better local ranking.

## Phase 2 — Mutate (10 min)

- *"The zz plant will never be sold again, and nothing replaces it."* What changes?
  (Its state becomes "gone", so its page should return 404 or 410. Remove links to it.)
  And if the snake plant took its place? (A permanent redirect, if it really is a
  replacement for customers.)
- *"We are adding Ireland, in English."* Which code? (`en-IE`.) Which pages change?
  (The new page and every existing version must list one another.) What about money?
  (Ireland uses euros, so someone must decide the prices. Changing £ to € is not enough.)

## Phase 3 — Debug (10 min)

| Seed | Break | Probes |
|---|---|---|
| Easy | `clean_phone` does not remove the extra 0 in "+44 (0)113" | The same number looks different |
| Medium | `problems` treats "back_soon" like "gone" | A plant that will return gets a 404 |
| Medium | `page_problems` lets `x-default` count as listing itself | A page that does not say its language passes |
| Nasty | `check` leaves out `visible_problems` | It raises no error. The snake plant's wrong price and the aloe's hidden rating disappear from the report |

**Strategists** debug this plan: *"Translate the monstera page with AI, add
hreflang=\"en-UK\" and publish it. Give customers 10% off if they leave a five-star
review."* There are at least four mistakes. (Nobody who knows the market has checked the
page. The code should be `en-GB`, and the pages need to point to each other. Offering a
discount for a review breaks Google's policy, and so does asking only for good ones.)

The **Nasty** one: the report gets shorter and every product's required fields still get
checked. But nothing compares the markup with the page any more.

---

## Scoring

| Phase | 5 | 3 | 1 |
|---|---|---|---|
| **Live** | Compares each value with the page, and asks which is right | Finds the price after a hint | Trusts the validator |
| **Explain** | Keeps complete, true and shown apart | Does so when asked | Says markup guarantees a rich result |
| **Mutate** | Names every page that changes, and who must check it | Gets there | Changes one page |
| **Debug** | Asks what is no longer checked | Finds it | Trusts the shorter report |

A pass is at least 3 in every phase. **A student who offers anything in return for a
review must repeat Phase 3.**

---

## Instructor: framing week 9

> **Your own pages now agree with one another. Next week is about what other sites say
> about you.** Six offers arrive. Some would break Google's policies, and one just needs
> the right label. And the site with the most links is not the one most worth asking.

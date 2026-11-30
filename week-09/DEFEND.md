# Week 9 — Friday defence

Forty minutes. It starts with an offer the student has not seen.

---

## Phase 0 — Live (5 min)

Read out a new offer, such as: *"We'll give your customers a 10% discount, and all we ask
is a normal link from your shop's home page."* The student asks what is being exchanged,
names any policy, and gives a clear, polite answer. Use a different offer for each
student. Include one that is fine if it is marked, and one with nothing wrong.

## Phase 1 — Explain (10 min)

1. *"We have 212 links. Is that good?"* — the number alone cannot tell us. 180 come from
   one paid footer, and there are 19 sites. Even the number of sites does not say why
   they link to us.
2. *"Your program flagged ten sites. How many are bad?"* — five. The other five are
   school blogs, from one class project. It also missed a paid link that used natural
   words. The best question of the week.
3. *"ownersblog.example links to Podmarsh 30 times. Should we contact it?"* — no.
   Podmarsh owns it, so those links do not show independent interest.
4. *"The watering chart returns 404. Why not redirect it to the home page?"* — the home
   page does not replace it. Three sites linked to the chart because it was useful, so
   ask whether it should come back.
5. *"We were paid to host casino pages, but marked all their links. Is that fine?"* — no.
   Marking links does not change why the pages are there. If they are on our site mainly
   to use its ranking signals, they go against the site reputation policy. Outside the
   EEA, they may get a manual action. For searchers inside the EEA, Google may treat them
   as separate from the main site. Our readers matter either way.

## Phase 2 — Mutate (10 min)

- *"Lower the 'same day' limit to four sites."* What happens to our flags? (Nothing. The
  only group has five.) What happens if we raise it to six? (The five false alarms go,
  but so might five real problems on another site. A limit cannot know why people
  linked.)
- *"The owner says that a new chart at /guides/new-chart replaces the old one."* What
  changes? (Its row in `targets.csv` gets that replacement, and its action becomes "add a
  redirect".) What else must they check? (That the new page exists and really does the
  same job.)

## Phase 3 — Debug (10 min)

| Seed | Break | Probes |
|---|---|---|
| Easy | `followed` does not split `ugc,nofollow` at the comma | A marked link counts as unmarked |
| Medium | `opportunities` counts links and not sites | One site with many links goes to the top |
| Medium | `action` says "add a redirect" even when nothing replaces the page | People go to a page that does not help them |
| Nasty | `by_fit` puts the sites with the most links first | It raises no error, and every site is relevant. But `ownersblog.example`, which Podmarsh owns, comes first |

**Strategists** debug this email: *"Hi! We love your blog. Our watering chart is the best
in the UK. Link to it with the words 'buy houseplants online' and we will link back to
you."* There are at least four mistakes. (It shows no knowledge of the site. "Best" has
no support, and the chart does not exist yet. It chooses the words, and it offers a link
exchange.)

The **Nasty** one: every site in the list fits the topic, so it looks right. Counting
links lets a competitor's own site go to the top. The code cannot see who owns it.

---

## Scoring

| Phase | 5 | 3 | 1 |
|---|---|---|---|
| **Live** | Finds the exchange, names the policy, and answers clearly | Gets there after a hint | Accepts a link for something in return |
| **Explain** | Gives the false alarms and the miss without being asked | Gives them when asked | Calls every flag bad |
| **Mutate** | Says what else must be checked | Finds the change | Trusts the new limit |
| **Debug** | Asks who owns the site, and what its readers would get | Finds it | Chooses the biggest number |

A pass is at least 3 in every phase. **A student who would buy, trade or hide a link in
order to rank must repeat Phase 0.**

---

## Instructor: framing week 10

> **You have checked the site from inside and outside. Next, you check it at scale.** Most
> of the visitors calling themselves "Googlebot" in the server logs are not Googlebot.
> Then your toolkit meets a site that it has never seen.

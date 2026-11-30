# Week 10 — Friday defence: Project 2

Forty minutes, after the two-hour audit and the instructor's grading.

---

## Phase 0 — Live (5 min)

Choose a URL that is not in the student's findings. They use their track's tool to say
whether it has a fault, and what shows it. Choose a page with **no** fault for at least
one in three students. "I found nothing wrong, and this is what I checked" is a good
answer.

## Phase 1 — Explain (10 min)

1. *"Your log has 1,760 Googlebot requests. Is Google crawling us a lot?"* — we only know
   that the name was used 1,760 times. 640 are really Googlebot.
2. *"The address belongs to Google, so why is it not Googlebot?"* — other Google services
   also fetch pages. We check the type of crawler, not only who owns the address.
3. *"35% of Googlebot's requests have parameters. How much will fixing it gain us?"* — for
   Quillfern, we have no reason to expect a gain. It is small, and its new guides are
   requested the same day. The best question of the week.
4. *"All of the redirects return 200 in the end. Is the move ready?"* — not yet. The
   pet-safety guide leads to a shop page. A person must compare what both pages are for.
5. *"Which finding did you reject, and why?"* — they name something that the owner did on
   purpose, or a kit result that they checked, with the evidence.

## Phase 2 — Mutate (10 min)

- *"The broken category page now works."* Which findings might disappear or appear? (Its
  own fault goes. A new crawl can now find the pages under it, and may show faults
  that were hidden. The audit must be run again.)
- *"Raise the effort of your first job by one."* What changes? (They calculate its new
  score and order, then say what evidence would settle it. **They must not say that the
  score proves the order.**)

## Phase 3 — Debug (10 min)

| Seed | Break | Probes |
|---|---|---|
| Easy | `in_ranges` compares the start of the text, not the addresses | It accepts an address outside the range |
| Medium | `dns_check` does not use forward DNS | Anyone can give their address a false name |
| Medium | `causes` does not join pages to their lost parent | One broken category page looks like many faults |
| Nasty | `problem` accepts any target that is on the new site, and does not check the match | It raises no error, and every redirect ends at a page that works. One of them sends people who want plants for dark rooms to the home page |

**Strategists** debug this finding: *"Forty pages have a redirect chain. Owner: SEO. Fix:
improve redirects. Check: rankings go up."* There are at least four mistakes. (It counts
symptoms, does not name the extra stop, and gives no useful owner or exact fix. Rankings
do not prove that a redirect now takes one step.)

The **Nasty** one: the status codes look perfect. Even the correct check misses the
pet-safety page, because the titles share a word. Only a person can decide whether both
pages do the same job.

---

## Scoring

| Phase | 5 | 3 | 1 |
|---|---|---|---|
| **Live** | Checks the right evidence, and can say that nothing is wrong | Gets there after a hint | Guesses, or must find a fault |
| **Explain** | Separates names, facts and judgement | Does it when asked | Repeats what the tool says |
| **Mutate** | Says what must be crawled again, and what could change | Finds the direct change | Treats the score as proof |
| **Debug** | Compares what both pages are for | Finds it | Stops at status 200 |

A pass is at least 3 in every phase, **and** a pass for Project 2. A student who misses
Project 2 repairs it, then audits a new site before week 11.

---

## Instructor: framing week 11

> **You can now say what is wrong. Next, can you say what caused a change?** Clicks fall
> after a release. Clicks rise after a new title. In both cases, the calendar may have
> done most of it. Now you need something to compare with.

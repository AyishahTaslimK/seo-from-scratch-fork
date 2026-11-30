# Week 2 — Friday defence

Forty minutes. It starts with the student's own Search Console property.

---

## Phase 0 — Live (5 min)

The student shows their verified property in Search Console. If it has data, they choose
one number and say what it counts and what it leaves out. "No data yet" is fine, as long
as the property is verified. Never ask them to put the site's data in the repo.

## Phase 1 — Explain (10 min)

1. *"Position went from 7.90 to 14.82. Did Quillfern's rankings fall?"* — for the same
   searches it improved, from 7.90 to 6.25. One new search has 31,637 impressions at
   about position 34. The best question of the week, because even the *correctly
   weighted* number misleads when the mix of searches changes.
2. *"The plain average went from 7.475 to 7.025. Why not report that?"* — it gives a
   search with 10 impressions the same say as one with 30,000. It is wrong even though
   its direction happens to match the same-search comparison.
3. *"The page table has 7,616 more impressions than the property. Which one is wrong?"* —
   neither. Two of your pages in one results page count once for the property, and once
   for each page.
4. *"Why did splitting by device not show the fall?"* — brand searches on phones rose by
   more than non-brand searches on phones fell.
5. *"Thirteen pages rose by more than the season. Did our work cause that?"* — we cannot
   tell. The season factor comes from one year, is the same for every page, and does not
   allow for the extra searches for the shop's name.

## Phase 2 — Mutate (10 min)

- *"The shop's name is often typed as 'quill fern'. Count it as brand."* Builders: the
  default for `names`. Strategists: where they would define brand, and which past
  reports it makes hard to compare with new ones.
- *"Report 14-day periods."* What can stay the same (`windows` accepts any whole number
  of weeks)? What breaks (this data has totals only for 28-day periods, except in
  `daily.csv`)? And what gets less certain, with fewer clicks in each segment?

## Phase 3 — Debug (10 min)

| Seed | Break | Probes |
|---|---|---|
| Easy | `ctr` averages each row's CTR | The two-row test expects 12% and gets 20%. Can they say why 20% is wrong? |
| Medium | `windows` moves last year back 365 days | Every start date becomes a Sunday for last year, so the weekdays no longer match |
| Medium | `compare_segments` leaves out segments that are missing from `before` | New segments disappear without an error |
| Nasty | `totals` returns the plain mean for `position` | It raises no error, and 7.48 to 7.03 looks more believable than the correct answer |

**Strategists** debug a one-paragraph report. Give them this: *"Position fell to 14.82
because of the site change. 4,809 people clicked. Every segment grew."* Each sentence has
at least one mistake.

The **Nasty** one: the wrong number is more convincing than the right one. Students who
check whether a number looks sensible will keep the bug. Students who work out two rows
by hand will find it.

---

## Scoring

| Phase | 5 | 3 | 1 |
|---|---|---|---|
| **Live** | Says what the number counts and leaves out | Verified, but unsure what the number counts | Not verified, and no plan |
| **Explain** | Finds the changed mix of searches without help | Finds it with a nudge | Says rankings fell |
| **Mutate** | Names the change and what it makes hard to compare | Gets there | Cannot place the change |
| **Debug** | Checks by hand before trusting a likely number | Finds it | Guesses |

A pass is at least 3 in every phase. A student whose site is not verified may pass, but
agree a date for it before Monday.

---

## Instructor: framing week 3

> **You know how many people click. You do not know what they were trying to do.** Next
> week, "unkillable plants" and "best first houseplant" turn out to be the same job, even
> though they share no words. "Monstera" turns out to be two jobs.

# Week 4 — Pages that deserve the click

> **Destination**
> Given a page, its reader's questions and a fact sheet, you can say what the page fails
> to answer and which claims nothing supports. Builders ship a command that finds these
> problems. Strategists ship five rewritten pages with neither problem.

Week 3 gave each page a job, and many pages do it badly. This week they get better, using
only facts that Quillfern can support. You will also meet a page that comes first on the
bench and helps nobody.

---

## The week

| Day | Folder | What you'll be able to do |
|---|---|---|
| Mon | `day-1/` | Find weak titles and headings (B) · write ten titles and descriptions (S) |
| Tue | `day-2/` | Check whether a page answers its reader (B) · write two briefs (S) |
| Wed | `day-3/` | Find claims without support (B) · rewrite two pages, one about pet safety (S) |
| Thu | `day-4/` | Find old, similar and incomplete pages (B) · decide what happens to 14 pages (S) |
| Fri | `milestone/` | A page audit from one command (B) · five rewritten pages (S) |

**There is a new web for weeks 4 to 6.** `seolab.fakeweb.web2()` adds pages and faults to
the one you know. Weeks 1 to 3 still use the old one. You can put your own edited files on
top of the new web: see the top of `seolab/fakeweb.py`.

To see the new web, start the bench with `Bench(web2())`, or add `--web2` to the command:
`python3 -m seolab.bench --web2 page URL`.

---

## The rule from this week on

**No fact, no claim.** If you need an answer that no fact supports, ask someone who would
know, or leave it out. Pet-safety claims must match the plant's scientific name, name the
source, and give the date it was read.

---

## Before Monday

Read all of `seolab/facts/README.md`. `business.csv` is mostly invented.
**`pet_safety.csv` is real safety information.** Do not change it, and do not add to it
from memory, from a chat or from another website.

---

## Outside-view question

> *A museum label has 60 words for a painting. What does its writer leave out, and how do
> they choose?*

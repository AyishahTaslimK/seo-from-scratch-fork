# Week 4 Milestone — Pages with an answer and a fact

> **Builders** ship one command that says which pages to look at. **Strategists** ship
> five rewritten pages, and a report that does not mistake the bench for Google.

---

## Builders — `build/`

| File | Where it comes from |
|---|---|
| `onpage.py`, `coverage.py`, `claims.py`, `inventory.py` | **copy** from this week's days |
| `page_audit.py` | new: `audit`, `report` and a command |

```bash
python3 week-04/milestone/build/page_audit.py
```

The report lists things to look at. It does not say what is wrong, or what matters most.

## Strategists — `strategy/`

| File | Where it comes from |
|---|---|
| `watering.html`, `pets.html` | **copy** from day 3, replacing the files here |
| `leeds.html`, `aloe.html`, `easy.html` | rewrite the copies of the current pages |
| `compare_pages.py` | given |
| `REWRITE_REPORT.md` | new |

`easy.html` is the page that week 3 chose to take over from the other beginner pages. Do
not redirect those pages yet. Two of its plants are listed as toxic to cats and dogs, so
**it must link to `/guides/pets`**. Aloe vera is listed as toxic too, so add that link to
the aloe page as well.

| Section | What goes in it |
|---|---|
| The results | Questions answered and bench positions, before and after |
| What changed for the reader | Two pages: their most important question, and where it is answered |
| What the bench says, and does not | Why it does not predict Google, and why the stuffed page is not the winner |
| Before we publish | Who checks each page, and how you will judge the change |

---

## Check it

```bash
pytest week-04/milestone/build -v       # or
pytest week-04/milestone/strategy -v
```

Then read each page aloud, and run `ai/editor.md` on it. Passing the tests means that the
required words are there and the checks found nothing. It does not mean that a page is
good, true or safe. Keep your five pages for Project 1 in week 6.

## Friday

You are given a new sentence, and decide whether it can be published. See `DEFEND.md`.

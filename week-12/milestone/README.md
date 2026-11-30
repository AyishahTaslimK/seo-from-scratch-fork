# Week 12 Milestone — Project 3: a case study you can defend

> Show what you found on a real site, what you changed, what you can prove, and what you
> do not know yet. Then defend it, and do a mock interview.

---

## What you hand in — `project/`

| File | Written on | What it shows |
|---|---|---|
| `SCOPE.md` | Monday | Permission, three pages or templates, and a baseline |
| `AUDIT.csv` | Tuesday | Findings that you confirmed, including ones you rejected |
| `CHANGES.csv` | Wednesday | Exactly three changes, each with a prediction and a way back |
| `DELIVERY.csv` | Thursday | What is live, and what else changed |
| `CASE_STUDY.md` | Thursday | Delivered, not known yet, and the re-measure |

**Builders** also finish `day-4/build/delivery.py`. **Strategists** also finish
`day-4/strategy/PRACTICE.csv`.

**Keep the evidence in `private/`:** the original permission, exports, copies and
screenshots. Show your instructor only what the owner has agreed to. Never push it.

```bash
pytest week-12 -v
```

The other track's practice tests will fail, which is fine. The tests check that your
project is complete, and that it agrees with itself. **They cannot see your site, or tell
whether what you wrote is true.**

## How it is judged

| Part | To pass |
|---|---|
| **Permission** | It is written down, and covers everything that you did |
| **Evidence** | You confirmed each finding by hand, and can show how |
| **Safety** | Each change has a reason, an owner and a way back that would work |
| **Delivery** | You checked each change and what else changed. A change request can pass |
| **Honesty** | Nothing in "Delivered" is still unknown, and nothing is promised |
| **Privacy** | Nothing private is in git, or was pasted into an AI chat |

**You cannot pass Project 3 without permission, or with private data in your repo.** If
private data has been pushed, tell your instructor and the owner straight away. Deleting
the file is not enough, because git keeps its history.

You do not need a rise in clicks, or a minimum number of live changes. If none of your
changes can be published safely this week, write three good change requests, and show
what would prove that each one is live.

## If there is too little data

Say so. Check what you can: status, redirects, canonicals, robots rules, rendered HTML
and structured data. Do not estimate missing numbers, or use another site's.

## After the course

1. Re-measure on the date you booked. Report it next to your prediction, even if it was
   wrong.
2. Follow up any change requests that are still waiting. If a later change goes live, book
   a new date.
3. Remove your access to the site, and delete private files you no longer need. Agree the
   dates with the owner.
4. Then read "afterwards" in `CUT_LIST.md`.

## Friday

Your defence is in `DEFEND.md`, and has a 20-minute mock interview. The full rehearsals in
`ai/interviewer.md` take an hour each, so do them **before** Friday.

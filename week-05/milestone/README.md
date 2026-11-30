# Week 5 Milestone — Every URL has one state

> **Builders** ship a report with one state and one reason for every URL. **Strategists**
> ship an audit with one row for each cause, and any privacy risk first.

---

## Builders — `build/`

| File | Where it comes from |
|---|---|
| `fetchlog.py` | **copy** from week 1 |
| `directives.py`, `statuses.py`, `canonicals.py`, `sitemaps.py` | **copy** from this week's days |
| `index_report.py` | new |

```bash
python3 week-05/milestone/build/index_report.py
```

Add a folder to check your own edits on top of the site. You will use that in Project 1.

## Strategists — `strategy/`

| File | Where it comes from |
|---|---|
| `AUDIT.md` | new |

| Section | What goes in it |
|---|---|
| In short | What the owner needs to know, and anything private that is exposed |
| The causes | A row for each cause, with its URLs, owner, fix and check |
| Why this order | Your first three, and an easy fix that can wait |
| Leave these alone | URLs that are not ready and should stay that way |
| What I cannot know | What you cannot see, and what you are not sure of |

Count causes, not URLs. One wrong robots.txt rule that blocks two guides is one problem.

---

## Check it

```bash
pytest week-05/milestone/build -v       # or
pytest week-05/milestone/strategy -v
```

Keep your report or audit. Project 1 starts from it on Friday of week 6.

## Friday

The owner asks you to hide something. See `DEFEND.md`.

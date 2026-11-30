# Week 1 Milestone — Twelve pages, twelve stages

> **Builders** ship a command that traces any list of pages. **Strategists** ship a stage
> map that separates faults from pages somebody kept out on purpose.

Both tracks trace the same list: `seolab/data/week1/milestone_pages.csv`.

---

## Builders — `build/`

| File | Where it comes from |
|---|---|
| `explain.py` | **copy** from day 3 |
| `stage_report.py` | new: `diagnose_rows`, `report`, and a command |

```bash
python3 week-01/milestone/build/stage_report.py week1/milestone_pages.csv
```

A plain name such as `week1/milestone_pages.csv` is looked up in `seolab/data/`. For any
other file, give its full path.

## Strategists — `strategy/`

| File | Where it comes from |
|---|---|
| `STAGE_MAP.md` | new |

| Section | What goes in it |
|---|---|
| The map | Page, stage, evidence, and a verdict: fault, intended or working |
| What to fix first | Three faults in order, and what would show each fix worked |
| What to leave alone | Something that looks like a fault and is not |
| What I cannot tell | Two limits of the bench and this data |

Verdicts are judgements. You will defend yours on Friday, so write down what you would
ask the owner.

---

## Check it

```bash
pytest week-01/milestone/build -v       # or
pytest week-01/milestone/strategy -v
```

Then run `ai/editor.md` on your work and `ai/defend.md` as a rehearsal.

## Friday

You draw the four stages from memory. Then you get a page you have not seen. See
`DEFEND.md`.

# Week 2 Milestone — A baseline you can repeat

> **Builders** ship one command that writes the baseline report. **Strategists** ship a
> report the shop's owner can read in two minutes. Everyone shows that their own site is
> verified in Search Console.

---

## Builders — `build/`

| File | Where it comes from |
|---|---|
| `gsc.py`, `reconcile.py`, `segment.py`, `compare.py` | **copy** from this week's days |
| `baseline.py` | new: `build` and a command |

```bash
python3 week-02/milestone/build/baseline.py --out report.md
```

## Strategists — `strategy/`

| File | Where it comes from |
|---|---|
| `BASELINE_REPORT.md` | new |

| Section | What goes in it |
|---|---|
| In short | What rose, what fell and what is unknown |
| What changed | Clicks, both positions and segments, with before and after numbers |
| How sure we are | Searches we cannot see, the season, and the limits of comparing before with after |
| What we should ask next | Two questions, each with the evidence it needs |
| My own site | When and how it was verified |

**Keep your site's data out of this repo, which may be public.** That means no exports,
searches or click counts. If the site is private, leave out its address too. Builders
show their property to the instructor and do not add it to a file.

---

## Check it

```bash
pytest week-02/milestone/build -v       # or
pytest week-02/milestone/strategy -v
```

## Friday

You begin by showing your own verified property. See `DEFEND.md`.

# Week 3 Milestone — A keyword map, and ten pages to defend

> **Builders** ship a command that turns raw files into a keyword map. **Strategists**
> ship a finished map and defend the first ten pages they would work on.

---

## Builders — `build/`

| File | Where it comes from |
|---|---|
| `intent.py`, `expand.py`, `cluster.py`, `map_pages.py` | **copy** from this week's days |
| `keyword_map.py` | new: `build` and a command |

```bash
python3 week-03/milestone/build/keyword_map.py --out map.csv
```

The command writes `gap` and `review`. It does not say what to do about them: a person
decides that after checking. Week 1's `stage_report.py` helps with the gaps.

## Strategists — `strategy/`

| File | Where it comes from |
|---|---|
| `KEYWORD_MAP.csv` | **copy** your day 4 rows, and add a priority from 1 to 10 |
| `PRIORITIES.md` | new |

| Section | What goes in it |
|---|---|
| How I chose | Value, intent, work, season and volume range, and why volume alone is not enough |
| The first ten | Each page, why now, and how you will check the work |
| What would change the order | Three facts you do not have |

---

## Check it

```bash
pytest week-03/milestone/build -v       # or
pytest week-03/milestone/strategy -v
```

Keep the map. Week 4's rewrites, week 6's links and Project 1 all start from it.

## Friday

You get a real search you have not seen. You guess its intent, then check your guess. See
`DEFEND.md`.

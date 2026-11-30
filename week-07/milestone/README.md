# Week 7 Milestone — What really arrives?

> **Builders** ship one report on scripts, phones and real visits. **Strategists** ship a
> brief that a developer can act on without asking them.

---

## Builders — `build/`

| File | Where it comes from |
|---|---|
| `renderdiff.py`, `parity.py`, `vitals.py`, `waterfall.py` | **copy** from this week's days |
| `render_report.py` | new |

```bash
python3 week-07/milestone/build/render_report.py
```

"Look first at" only appears when phones have an LCP problem in the field data. These lab
runs cannot explain slow taps or a page that moves.

## Strategists — `strategy/`

| File | Where it comes from |
|---|---|
| `DEV_BRIEF.md` | new |

| Section | What goes in it |
|---|---|
| In short | What visitors notice and what to do first, with no unexplained terms |
| The work | Each place, what happens now, what to change, and how we will know it is done |
| Evidence | Recordings or numbers, the device, and the kind of data |
| Do not change | Two things that look wrong and are fine |
| What to expect | What could improve, when the data will show it, and what you will not promise |

Give the brief to someone who was not in the lesson. If they need to ask what a row means,
rewrite it.

---

## Check it

```bash
pytest week-07/milestone/build -v       # or
pytest week-07/milestone/strategy -v
```

Then run `ai/editor.md` and `ai/defend.md`.

## Friday

You get eight numbers, and work out which one to report. See `DEFEND.md`.

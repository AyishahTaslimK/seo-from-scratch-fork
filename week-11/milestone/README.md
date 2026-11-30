# Week 11 Milestone — Decisions you can defend

> **Builders** ship a report that follows the plan, or refuses to give a result.
> **Strategists** write one memo with decisions about a drop, a forecast and a test.

---

## Builders — `build/`

| File | Where it comes from |
|---|---|
| `effect.py` | **copy** from day 4 |
| `experiment.py` | new |

```bash
cd week-11/milestone/build && python3 experiment.py
```

The report refuses to give a result if the plan was written too late, the test has not
finished, or a pair is wrong. **It cannot find out if somebody changed the plan's date, or
chose the control pages after seeing the results.** That is why plans are saved in git
before a test starts, and why people review them.

## Strategists — `strategy/`

| File | Where it comes from |
|---|---|
| `DECISION.md` | new, using your four documents from this week |

| Section | What goes in it |
|---|---|
| In short | Three decisions, for an owner who has five minutes |
| The decisions | Each one's evidence, owner and next date |
| What we know, and what we do not | For the drop, the forecast and the test |
| What would change our mind | One new fact for each |
| What we will not promise | So that nobody turns a range into a promise |

---

## Check it

```bash
pytest week-11/milestone/build -v       # or
pytest week-11/milestone/strategy -v
```

Then run `ai/editor.md` in red-team mode, and ask it: *"Which sentence claims more than
this data can show?"* Check its answer yourself, then run `ai/defend.md`.

## Friday

You get a result that you have not seen, and use a rule that was written before it. See
`DEFEND.md`.

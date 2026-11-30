# Week 9 Milestone — A link plan you could show an editor

> **Builders** ship a link report that shows its own mistakes. **Strategists** ship a
> plan that starts with the shop's own fixes and refuses offers that break policy.

**Do not contact, pay or offer anything to anyone.**

---

## Builders — `build/`

| File | Where it comes from |
|---|---|
| `backlinks.py`, `linkrisk.py`, `linkgap.py`, `reclaim.py` | **copy** from this week's days |
| `link_report.py` | new |

```bash
python3 week-09/milestone/build/link_report.py
```

## Strategists — `strategy/`

| File | Where it comes from |
|---|---|
| `LINK_PLAN.md` | new |

| Section | What goes in it |
|---|---|
| In short | What our links really show, what to stop, and what to do first |
| What we fix | Our own work, with its owner and how we will know it is done |
| Prospects | Five sites, what their readers would gain, our evidence, and the first step |
| What we refuse | At least four kinds of offer, and the policy that each breaks |
| What the flags got wrong | The false alarms, the miss, and how a person checks |
| How we will judge this | What we will look at after 28 and 90 days, and what we will not promise |

Imagine that an editor on your list of prospects reads your whole plan. If any part would
embarrass you, change what you plan to do, not just the words.

---

## Check it

```bash
pytest week-09/milestone/build -v       # or
pytest week-09/milestone/strategy -v
```

Then run `ai/editor.md` on it. **Red-team mode starts this week.** Write *"red-team this"*
and ask for ways to show that one of your link judgements is wrong. Then check them, and
run `ai/defend.md`.

## Friday

You get an offer that you have not seen, and answer it. See `DEFEND.md`.

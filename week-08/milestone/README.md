# Week 8 Milestone — Ready to launch?

> **Builders** ship one check that covers products, places and languages. **Strategists**
> ship a launch pack that says what is ready and what is not.

---

## Builders — `build/`

| File | Where it comes from |
|---|---|
| `richdata.py`, `stockstate.py`, `places.py`, `hreflang.py` | **copy** from this week's days |
| `launch_check.py` | new |

```bash
python3 week-08/milestone/build/launch_check.py
```

## Strategists — `strategy/`

| File | Where it comes from |
|---|---|
| `product.html` | add markup to this page for the cast iron plant |
| `shop.html` | **copy** your Bristol page from day 3 |
| `hreflang_map.csv` | new: the UK and German pages for the cast iron plant |
| `LAUNCH.md` | new |

| Section | What goes in it |
|---|---|
| In short | What is ready, what is not, and what the owner should launch now |
| Before launch | Each check, its owner, its evidence, and whether it is done |
| What would stop it | Three reasons to stop, and why they matter to customers |
| After launch | What to check on the first day and after 28 days, and what markup cannot guarantee |

**The German page does not exist yet,** and neither do its prices or its legal checks.
Your map is only a plan. Say so, and do not let Germany delay the UK pages.

---

## Check it

```bash
pytest week-08/milestone/build -v       # or
pytest week-08/milestone/strategy -v
```

Then run `ai/editor.md` and `ai/defend.md`. Passing these checks does not mean that Google
will show a rich result.

## Friday

You get a page that passes a validator, and decide whether to publish it. See `DEFEND.md`.

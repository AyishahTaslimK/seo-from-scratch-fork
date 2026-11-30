# Project 1 — Repair Quillfern

> Fix six weeks of faults without breaking what already works. **Builders** write a
> script that can be run again. **Strategists** repair a copy by hand. Both tracks
> predict each change before they make it.

---

## Start

Make a full copy of the site. **Strategists:**

```bash
python3 -m seolab.copy_site week-06/milestone/strategy/site
```

Commit your copy. It is an invented site, so nothing in it is private.

**Builders** start from a copy outside `strategy/`. Anything in `private/` is ignored by
git, so this is a good place for your copy and your output:

```bash
python3 -m seolab.copy_site private/source
```

`copy_site` never overwrites a copy. If you want a new one, use another folder name.

## What the site needs

`seolab/data/week6/repair.json` is the full list. In short:

| Area | What must be true |
|---|---|
| **Private pages** | `/wholesale` and `/staging/home` return 401, and robots.txt does not mention them |
| **Index** | finished pages are in the index. Pages that should stay out do, and crawlers can read their `noindex` |
| **Pages that have gone** | they return 404 or 410, and no page links to them |
| **Redirects** | each one takes one step and is permanent, because the owner says that the sales have ended for good |
| **Canonicals** | each indexed page names itself |
| **Links** | they have an `href` and clear text, and lead to a page that returns 200. Every indexed page is at most two clicks from the home page |
| **Sitemap** | it lists every indexed page once, and nothing else. Leave out `lastmod`, because nobody knows the true dates |
| **Words** | no unsupported claims. Pet-safety facts appear only on `/guides/pets`, with their source. Other pages may link to it |
| **Guard pages** | none of them goes down on the bench |

**The owner's answers:** the fiddle leaf fig, large monstera, glazed pots and pair of
pothos are separate products on sale. The gift bundle is not ready, so leave it out of the
index. `/trade` and `/guides/care-sheet` must open for anyone with the link, but stay out
of results.

**Not yours to fix:** `/plants/calathea` and `/guides/ask` have server errors. Leave them
and the links to them, and report them.

### Two things that surprise people

- **Deleting a file does not remove its page.** The older copy underneath shows through.
  Set its redirect or status in `_server.json`.
- **401 in `_server.json` only stands in for a login.** On a real site, you need a real
  one.

## Check it as you go

Run this after every change. It shows what is still wrong, and how the 20 searches have
moved:

```bash
python3 -m seolab.repair_check week-06/milestone/strategy/site
```

**Builders:** run your script, then check its output. Each run needs a new output folder:

```bash
python3 week-06/milestone/build/repair.py private/source private/out-1
```

```bash
python3 -m seolab.repair_check private/out-1
```

---

## Builders — `build/`

| File | Where it comes from |
|---|---|
| `repair.py` | new. You may copy in any of your own files from weeks 1 to 6 |
| `CHANGES.csv`, `RESULTS.md` | new |

Use the wording in `approved.json` exactly, and write nothing new. Running your script on
its own output must change nothing.

## Strategists — `strategy/`

| File | Where it comes from |
|---|---|
| `site/quillfern.example/` | your copy, repaired by hand |
| `CHANGES.csv`, `RESULTS.md` | new |

Start with your five pages from week 4, and check that their links still work. You may
use the wording in `approved.json`. Any other claim needs a fact.

## Both tracks

Write each prediction in `CHANGES.csv` **before** you make the change. Add its result
afterwards. **A prediction that turned out to be wrong is worth more than one you
changed later.** Commit your predictions as you go, so that the history shows their order.

---

## Check it

```bash
pytest week-06/milestone/build -v       # or
pytest week-06/milestone/strategy -v
```

**"0 problems" does not mean that every page is good or true.** The checks cannot judge
your writing, notice every unsafe claim, or tell you about Google. Read each changed page
aloud. Compare every pet-safety fact with the sheet again. Then run `ai/editor.md`
and `ai/defend.md`.

## Friday

You show your repair, read three pages aloud, and explain a prediction. If you do not
pass, fix Project 1 before you start week 7. See `DEFEND.md`.

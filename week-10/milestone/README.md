# Week 10 Milestone — Project 2: a site you have not seen

> Both tracks audit the same unseen site. **Builders** use the toolkit they wrote.
> **Strategists** use the given facts tool. Each finding needs a page it affects, its
> evidence, one cause, an owner, a fix and a way to check it.

---

## Before Friday

| Track | Do this |
|---|---|
| **Builders** | Copy all seven files from `day-4/build/`, **unchanged**. `test_toolkit.py` should pass |
| **Strategists** | Practise with `site_facts`, on Quillfern. Save its facts as a CSV file, and filter them |

## On Friday: two hours

Your instructor gives you a folder that holds the invented site. **Put it in `private/unseen/`,**
so you have `private/unseen/<site>/OWNER_NOTES.md`. Git ignores `private/`. Never commit the
site, post it anywhere or share your findings, because each group gets a different site.
You can use your own notes, this repo and the sources. Do not use AI tools, or ask other
students for help, until the findings are in.

1. **Read `OWNER_NOTES.md` first.** It explains some things that look like faults.
2. Collect the evidence (replace `SITE` with the site's name):

**Builders**, from `week-10/milestone/build/`. This makes a list of **possible** causes.

```bash
python3 kit.py SITE --folder ../../../private/unseen --save ../../../private/candidates.csv
```

**Strategists**, from the course folder:

```bash
python3 -m seolab.site_facts SITE --folder private/unseen --save private/facts.csv
```

```bash
python3 -m seolab.site_facts SITE --folder private/unseen --url /PAGE
```

The second command shows one page's links and HTML. Look at two or more pages in each
folder, because pages in a folder often share a template. **`site_facts` does not say what
is wrong,** so look for:

| Look for | Where |
|---|---|
| A page that is in the sitemap, but is blocked or `noindex` | `robots_rule`, `noindex` |
| Errors, and redirects that take more than one step, or never end | `status`, `goes_to` |
| A page that returns 200, but says that it has gone | its text |
| A redirect to a page that does a different job | both pages, and the owner's notes |
| A canonical that names a page with a different job | `canonical` |
| The same title on different pages | `title` |
| A page that no page links to, even through a redirect | `pages_linking`, then `goes_to` |
| Required fields that are missing from structured data | the HTML of one page in each folder |

3. **Open each possible fault, and decide if it is real.** Leave out anything that the
   owner did on purpose.
4. Fill in `FINDINGS.csv` in your track's folder, then write `AUDIT.md`.

## How to fill in FINDINGS.csv

| Column | What goes in it |
|---|---|
| `cause` | one of the ten names in `day-4/README.md` |
| `change` | exactly what the table in `day-4/README.md` asks for. A full URL or its path are both fine |
| `urls` | at least one URL where you can **see** the fault, with a space between URLs. For a bad link, that is a page that has the link (or the URL itself, if it is in the sitemap). Do not add pages that are not affected |
| `evidence` | what you saw, such as a status, tag or link (four words or more) |
| `owner` | who makes the change: `owner`, `editor` or `developer` |
| `fix` | the change to make (four words or more) |
| `check` | how to prove that the fix worked (four words or more) |

**Use one row for each cause.** If a broken or blocked category page explains why other
pages have no links, do not give those pages their own rows.

---

## Check it

```bash
pytest week-10/milestone/build -v       # or
pytest week-10/milestone/strategy -v
```

These tests only check the **form** of your audit. They know nothing about the unseen
site, so passing them does not mean that your findings are right.

## How it is graded

| Part | To pass |
|---|---|
| **Precision** | at least 85% of your findings are right |
| **Missed faults** | no more than two |
| **Repeated causes** | none |
| **Judgement** | your evidence, owners, fixes and checks make sense. Your instructor reads every row |

A finding that is not in the instructor's key is not always wrong. If your evidence
proves another real fault, your instructor can accept it. These limits are the course's.

**If you miss the pass, repair your audit before week 11.** Find out why each mistake
happened. Builders add a failing test before changing their kit, then copy it from
`day-4/build/` again. Then your instructor
gives you a **new** site.

Run `ai/editor.md` and `ai/defend.md` **after** you hand in your findings. Do not paste
in the unseen site. Then see `DEFEND.md`.

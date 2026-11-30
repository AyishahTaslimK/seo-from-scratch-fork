# Day 2 — Audit, confirm, choose three

> **By the end of today** you have an audit where every finding was confirmed by hand, and
> exactly three changes to make.

---

## Read first

- [ ] Search Console Help — [URL Inspection tool](https://support.google.com/webmasters/answer/9012289): the difference between the indexed result and the live test · 15 min
- [ ] Your own notes from weeks 1 to 10, about tools that were wrong · 15 min

---

## What you need to know

### Draw this first

Draw three boxes: **what the tool says**, **what the page sends** and **what Google's
report says**. Choose one page, and write one fact in each. If they disagree, the
difference is your first finding.

### Use your tool for clues

**Builders**, from `week-10/milestone/build/` (replace SITE, such as `www.your-site.com`):

```bash
python3 kit.py SITE --folder ../../../private/before
```

**Strategists**, from the course folder:

```bash
python3 -m seolab.site_facts SITE --folder private/before --save private/facts.csv
```

**"0 symptoms" does not mean that the site has no faults.** Try it on Thursday's practice
copy. The Builders' kit finds **0 symptoms**, but two pages have `noindex`. It only flags
`blocked`, `noindex` and `no links` for pages **in the sitemap**, and this copy has no
sitemap. Many real sites use a sitemap index, which the copy tool cannot read. **So
everyone should run `site_facts` as well**, and read every row:

```bash
python3 -m seolab.site_facts www.harbourloaf.example --folder seolab/data/week12/after
```

**The copy only has the pages on your list.** Some tool results need extra care:

| Result | What it means here |
|---|---|
| Status 0, or "not fetched" | nobody asked for the page. It is not broken |
| "No links", or 0 pages linking | none of the **copied** pages link to it. Others might |
| No duplicate titles | none on the **copied** pages. Others might have the same title |
| Not in the sitemap | the copy keeps only your pages from the first sitemap it can read. If the site uses a sitemap index, check by hand |
| A wrong redirect | some share no words, but do the right job. Compare what both pages are for |
| An empty page | the content might be added by JavaScript. Check the rendered HTML, as in week 7 |

### Confirm each finding by hand

Open the page, its HTML and its headers. Then look at it in **URL Inspection**, if your
access allows. Its indexed result shows what Google saved **before**. The live test shows
what Google can get **now**, but it cannot tell you which canonical Google will choose.
"URL is on Google" does not guarantee that people will see the page in results.

For product pages and breadcrumbs, the
[Rich Results Test](https://search.google.com/test/rich-results) can check a public page
you may work on. Never paste private code into it. Passing does not mean that
Google will show a rich result.

### Choose exactly three

Use impact, confidence and effort, then ask two more questions: **"Can we undo it?"** and
**"Can we check it by Thursday?"** A change with a lower score may be a better choice for
this week. Agree your three with the owner.

| `AUDIT.csv` column | What goes in it |
|---|---|
| `page` | its path, or the template's name |
| `stage` | the first stage where the page is lost: `crawl`, `index`, `rank` or `click` |
| `finding`, `evidence` | what is wrong (four words or more), and what you saw (five or more) |
| `confirmed_by` | how you checked it by hand (four words or more) |
| `decision` | `fix now` (exactly three), `later` or `not a fault` |

---

## Exercises

**Everyone**: fill in `milestone/project/AUDIT.csv`. Include anything that you rejected.

```bash
pytest week-12/milestone/project -v -k audit
```

**Together, in the live hour:** show one finding that you rejected after checking it. The
group decides if your evidence is strong enough.

---

## Predict-then-run

Choose one finding. Before you open URL Inspection, write down what you expect the indexed
result and the live test to say. If they are different, what could explain it?

---

## Before you close the laptop

Run `git status`, commit, push, fill in the signal log.

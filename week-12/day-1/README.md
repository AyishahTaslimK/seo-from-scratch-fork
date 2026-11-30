# Day 1 — Permission, scope and a baseline

> **By the end of today** you have written permission, three pages or templates, a saved
> baseline and a private copy of the pages.

---

## Read first

- [ ] Search Console Help — [Managing owners, users and permissions](https://support.google.com/webmasters/answer/7687615): what each role can do · 10 min
- [ ] Google — [Do you need an SEO?](https://developers.google.com/search/docs/fundamentals/do-i-need-seo): read it as if you were the owner · 10 min
- [ ] Paste `ai/advisor.md` into a fresh chat, and say **"week 12"** · 30 min. Remove anything private first

---

## What you need to know

### Draw this first

Draw four people: the one who **owns** the site, the one who **gives permission**, the one
who **publishes**, and the one who **is called if it breaks**. They may be the same
person. If you cannot name one of them, find out first.

### Write permission down

An email that says what you may do is enough for this course. Your own site needs a
written scope too. Keep the original in `private/`. `SCOPE.md` only needs roles:

| Write | Why |
|---|---|
| Who gave permission, and when | someone with the right to give it |
| What it covers | which pages, changes and tools |
| What must not change | so that everyone agrees before something goes wrong |
| Who publishes, and who to contact in an emergency | so that you never have to guess |

This is not legal advice. If there is a contract, or you work with a regulated business,
ask the owner what else you need.

### Choose three pages or templates

Choose ones that matter to the owner, that you can change safely, and that show signs of
a problem. A template can change hundreds of pages at once. **If you choose one, list every
kind of page that it controls, and test it on one page first, if you can.**

### Save a baseline, even if it is small

Export the last **28 full days** for these pages, and the same days last year if you have
them. Keep the files in `private/`. The newest Search Console data can still change, so
end a few days ago. If there is too little to see a pattern, write "no" for **Enough
data**. That is an honest answer. **Never use Quillfern's numbers, or another site's, as
your own.**

### Copy the pages, carefully

Create the folder first:

```bash
mkdir -p private
```

Save this as `private/scope.json`, and replace everything marked REPLACE:

```json
{
  "site": "https://REPLACE-www.your-site.com",
  "permission": {
    "given_by": "REPLACE with a role, such as the owner",
    "date": "REPLACE with YYYY-MM-DD",
    "covers": "REPLACE with what you may fetch and change"
  },
  "urls": ["/REPLACE-page-1", "/REPLACE-page-2"]
}
```

The tool adds the home page for you. **Read the top of `seolab/live.py`**, which lists what
the tool does and does not do. If your permission covers it, run this from the course
folder:

```bash
python3 -m seolab.live private/scope.json private/before
```

If it stops, **do not try to get around it.** If the server says 429 or 5xx, stop for the
day and tell the owner. If one page has a server error, take it off the list tomorrow and
check it by hand. Some sites block tools like this. Save those pages from your browser in
`private/`, and do your checks by hand.

---

## Exercises

**Everyone**: fill in `milestone/project/SCOPE.md`. Then run only its two tests:

```bash
pytest week-12/milestone/project -v -k "scope or baseline"
```

**Together, in the live hour:** swap scopes. Find one thing that could go wrong, and say
who would notice it and who would be called.

---

## Predict-then-run

Before you copy any pages, write down how many will return 200, redirect, or be blocked.
Was anything different? Write it in your signal log, without naming a private site.

---

## Before you close the laptop

Run `git status`, and check that nothing from `private/` is listed. Commit, push, fill in
the signal log.

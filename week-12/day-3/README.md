# Day 3 — Small changes that you can undo

> **By the end of today** three changes are live, or are with the person who can publish
> them. Each one has a prediction and a tested way back.

---

## Read first

- [ ] Google — [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide): how long changes can take · 5 min
- [ ] Your site's own guide to publishing, saving versions and going back to an old one · 20 min

---

## What you need to know

### Draw this first

Draw a path for each change: **saved copy → review → test → publish → check → undo**. Who
does each step? If you cannot draw "undo", you are not ready to publish.

### Write the plan first

| `CHANGES.csv` column | What goes in it |
|---|---|
| `url` | its path. Write it the same way in `DELIVERY.csv` |
| `what` | `status`, `redirect`, `title`, `description`, `h1`, `canonical`, `robots`, `content`, `links` or `structured data` |
| `was`, `now` | the exact values, or a short description for the last three kinds. Leave one empty if there is no value. Canonicals and redirects need full URLs |
| `reason` | what it fixes for people or crawlers (six words or more) |
| `prediction` | what you expect, and how you will check it (six words or more). Never promise a result |
| `rollback` | exactly how to undo it (six words or more) |
| `owner` | the role of the person who makes it |
| `state` | `live` or `change request` |

Robots values are the rules you expect from **both** the HTML and the header, in
alphabetical order, with ", " between them. Join several `h1` headings with " | ".

Add one row for each thing that you plan to change. **There must be exactly three rows.**
If one release changes more than three things, make it smaller.

### Before you publish

1. The owner, or someone they trust, reads and **agrees to the exact change**.
2. Save the old version. Make sure that it opens, and that you know how to put it back.
3. Test it on a draft or test site, if you have one. Check the phone version too.
4. Choose a time when the person who can undo it is working, but not just before they
   go home.
5. Keep other changes to these pages out of the release. If you cannot, write them down.

**If you cannot do every step, make a change request.** Include everything in the row, and
ask for a reply. `change request` is a real answer, so your project can still pass.

### After you publish

Look at the page straight away. If it is broken, a person cannot use it, or something
important has changed by mistake, **undo it and tell the owner**. Don't leave it until
Thursday's check.

---

## Exercises

**Everyone**: fill in `milestone/project/CHANGES.csv` **before** you publish, and leave
its values alone afterwards. If the plan changes, change the plan before you publish.

```bash
pytest week-12/milestone/project -v -k changes
```

That also runs Thursday's delivery test, which will fail for now.

**Together, in the live hour:** read out one rollback. A partner pretends that the change
broke the page, and asks for each step, its owner and how long it will take.

---

## Predict-then-run

Could any of your changes also change a page you did not plan for? Write down one way,
and how you would notice. Check it after you publish.

---

## Before you close the laptop

Run `git status`, commit, push, fill in the signal log.

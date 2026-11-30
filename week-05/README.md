# Week 5 — Crawled, indexed, chosen

> **Destination**
> For any URL on a site, you can give its indexing state, the evidence, and the change to
> make, if it needs one. Builders ship a report with one state for every URL. Strategists
> ship an audit with one row for each cause, with any privacy risk first.

Week 4's pages are worth reading. But a page cannot help anyone in search if it is
blocked or marked `noindex`, or if its canonical sends search engines to the wrong page.
This week you find out what each URL tells a crawler, and whether that is what the owner
wants.

---

## The week

| Day | Folder | What you'll be able to do |
|---|---|---|
| Mon | `day-1/` | Find `noindex` rules that no crawler can read (B) · choose the right control (S) |
| Tue | `day-2/` | Tell real errors from soft ones (B) · plan fixes for 20 URLs (S) |
| Wed | `day-3/` | Check where each canonical leads (B) · match four requests to four controls (S) |
| Thu | `day-4/` | Compare a sitemap with the site (B) · explain six inspections (S) |
| Fri | `milestone/` | One state for every URL (B) · an audit with one row for each cause (S) |

This week uses `web2()`. To look at one page, run
`python3 -m seolab.bench --web2 page URL`.

---

## The rule from this week on

**First ask what the owner wants, and then choose the control.** The same 404 can be
right for one page and wrong for another. **If a page is private, it needs a login.**
Nothing else on this week's list keeps it private.

---

## Before Monday

In your own Search Console property, open the page indexing report. Write down one reason
it gives, with nothing private, and find out what it means on Google's help page. If the
report is empty, choose a reason from the help page.

Plan first, and change nothing yet. You will repair Quillfern in week 6. On a real site,
a mistake in robots.txt or with `noindex` can remove pages from search results.

---

## Outside-view question

> *A library's catalogue lists a book that is locked in a storeroom. Is the fault in the
> catalogue, the lock or the shelf? How would you find out?*

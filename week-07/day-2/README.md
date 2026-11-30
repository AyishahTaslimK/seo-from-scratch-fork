# Day 2 — Check the phone version first

> **By the end of today** you can find the text, links and markup that a page gives to
> computers but not to phones, and say who loses out.

---

## Read first

- [ ] Google — [Mobile-first indexing best practices](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing) · 15 min

---

## What you need to know

### Draw this first

Draw the same page on a phone and on a computer, side by side. Circle anything that only
the computer gets. Next to each circle, write who might need it.

### Google uses the phone version

Google uses the mobile version of a page for indexing and ranking. That is **mobile-first
indexing**. The layout can be different, but the main content should be equivalent. So
should the headings, title, description, robots rules and structured data.

### Closed or missing?

| On a phone | In the HTML? | Missing? |
|---|---|---|
| Text in a closed panel, such as `<details>` | yes | no |
| Text that arrives after a tap, swipe or typing | no | **yes** |

Google says that it will not load content that needs someone to interact with the page.
It also suggests using panels or tabs to save space, rather than removing content.

### Today's finding

**Three of the eight phone pages lose something, and each one loses something different.**

| Page | What phones do not get |
|---|---|
| `/plants` | four of the eight plant links |
| `/plants/monstera` | the Product markup |
| `/shops/leeds` | the step-free access section, and a link to delivery |

`/guides/watering` folds two sections on phones and loses nothing. The Leeds page
affects whether some people can visit the shop, so a small difference in HTML can be a
big one for a person.

Our check compares headings, paragraphs, links, titles and markup types. It does not
compare images, or check that the two markups have the same values. A small difference in
wording also looks like missing text, so read both pages.

---

## Exercises

**Builders**: write `parity.py`.

```bash
pytest week-07/day-2/build -v
```

**Strategists**: compare the recordings, then write `PARITY.md`.

```bash
cd week-07/day-2/strategy && python3 show_recording.py /shops/leeds mobile desktop
```

Then, from the course folder:

```bash
pytest week-07/day-2/strategy -v
```

**Together, in the live hour:** the Strategist describes a visitor with one need. The
Builder checks whether the phone page meets it. Try a wheelchair user and a shopper
looking for a peace lily.

---

## Predict-then-run

Which do you think loses more on phones: a page with closed panels, or a list with a
"Show more" button? Write down what you would look for in the HTML.

---

## Before you close the laptop

Commit, push, fill in the signal log.

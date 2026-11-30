# Day 4 — Two pages must point to each other

> **By the end of today** you can check language tags one page at a time and then in
> pairs (B), or plan three markets and the checks that each one needs (S).

---

## Read first

- [ ] Google — [Tell Google about localized versions of your page](https://developers.google.com/search/docs/specialty/international/localized-versions) · 15 min
- [ ] Google — [Managing multi-regional and multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) · 12 min

---

## What you need to know

### Draw this first

Draw boxes for the UK, US and German pages. Draw an arrow for each link from one page to
another. Any two boxes need arrows in **both** directions. Which arrow is missing from
the monstera pages?

### The code

A code starts with a language, such as `de`. You can add a region: `en-GB`. A region
cannot be used alone.

- **The United Kingdom is `GB`, not `UK`,** so `en-UK` is wrong.
- **`uk` on its own is a real code.** It means the Ukrainian language.
- `x-default` is for people whose language or region does not match any other version.

Our code lists are short, so never use them on a real site.

### The rules for each page

- List **itself** and every other version.
- Use full URLs that start with `https://`.
- Use its own URL, or the best match in the same language, as its canonical. In this
  course, each language page is its own canonical.

### The rule for each pair

Google says that if two pages **do not both point to each other, the tags will be
ignored**. Other pairs that do point to each other can still work. So one missing link
can affect one pair of pages and not the whole group.

### Today's finding

**All three monstera pages pass every check on their own. But the US page points to the
German page, and the German page does not point back.** No check of one page at a time
could find that.

There are two more faulty groups. The watering pages use `en-UK`. The US delivery page
leaves itself out, uses a URL that is not complete, and has the UK page as its canonical.

### Choosing URLs

| Choice | Good | Less good |
|---|---|---|
| Folder, such as `/de/` | easy to set up and look after | "de" might mean a language or a country |
| Subdomain, such as `de.` | easy to set up, and keeps sites apart | the same confusion |
| Country domain, such as `.de` | a strong sign of the country | costs more, with more to run, and covers one country |
| Parameter, such as `?lang=de` | | Google does not recommend it |

Google advises against sending people to another language automatically. It could stop
people, and search engines, from seeing every version. Give people links so that they can
choose.

### Translation is only a start

**Localisation** covers prices, taxes, delivery, returns, names, sizes, dates and the
words that people there search for. Someone who knows the market should check the page.
An expert should check the law. Do not publish a page that nobody has reviewed.

---

## Exercises

**Builders**: write `hreflang.py`.

```bash
pytest week-08/day-4/build -v
```

**Strategists**: run `show_hreflang.py`, fill in `hreflang_map.csv`, then write
`MARKETS.md`.

```bash
cd week-08/day-4/strategy && python3 show_hreflang.py /plants/monstera
```

Then, from the course folder:

```bash
pytest week-08/day-4/strategy -v
```

**Together, in the live hour:** three students stand for the UK, US and German pages.
They point to the pages that they list. Find the pair that does not point both ways.

---

## Predict-then-run

A site has five versions of one page, and each one links to all the others and to itself.
How many links is that, without `x-default`? How many pairs would stop working if one
page left out one link to another?

---

## Before you close the laptop

Commit, push, fill in the signal log.

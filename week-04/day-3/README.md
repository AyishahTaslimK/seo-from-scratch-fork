# Day 3 — No fact, no claim

> **By the end of today** you can find claims that no fact supports (B), or rewrite two
> pages so that every claim has a fact, including pet-safety claims (S).

---

## Read first

- [ ] `seolab/facts/README.md`, all of it · 8 min
- [ ] Google — [Helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): the E-E-A-T section · 5 min
- [ ] Google — [Search Quality Rater Guidelines](https://guidelines.raterhub.com/searchqualityevaluatorguidelines.pdf): sections 2.3 and 3.4 · 15 min
- [ ] ASPCA — [Toxic and non-toxic plants](https://www.aspca.org/pet-care/aspca-poison-control/toxic-and-non-toxic-plants): the introduction · 5 min

---

## What you need to know

### Draw this first

Write one claim from a page and draw an arrow to its fact, and another from that fact to
its source. If you cannot draw an arrow, remove the claim or ask someone who would know.

### What E-E-A-T is, and is not

It stands for experience, expertise, authoritativeness and **trustworthiness**. Google
says that trust matters most, and that E-E-A-T **is not itself a specific ranking
factor**. Its systems use a mix of factors that can identify content with good E-E-A-T.
They give that more weight for topics that can affect someone's health, finances or
safety. A pet-safety page can do real harm, so treat it that carefully.

### The same name, different plants

| Common name | ASPCA's plant | Quillfern's plant |
|---|---|---|
| rubber plant | Indian Rubber Plant, *Ficus benjamina*: listed as **toxic** | *Ficus elastica* |
| rubber plant | Baby Rubber Plant, *Peperomia obtusifolia*: listed as **non-toxic** | *Ficus elastica* |
| fiddle leaf | Fiddle-Leaf, *Philodendron bipennifolium*: listed as **toxic** | *Ficus lyrata* |

**None of these listings is for Quillfern's plant.** Matching by common name could give
readers either answer about a rubber plant, and neither would be supported. The author
found no ASPCA entry for Quillfern's rubber plant, fiddle leaf fig or ZZ plant. **That
does not mean that they are safe. It means that we must not say either way.**

"Non-toxic" does not mean "safe to eat" either. The ASPCA says that eating any plant can
cause vomiting and stomach upset, and that its list is not complete. We never write
"safe".

### Today's finding: what a checker can and cannot do

- It **catches** the stuffed page's `7`, `100`, `best` and `guaranteed`.
- It also **flags an honest sentence**, "This page does not say which plants are safe",
  and a price that may well be right. A flag means "look again".
- It **misses a false sentence**: "The Leeds shop opens at 5 and closes at 10." Both
  numbers are in the facts. The hours are the wrong way round.

---

## Exercises

**Builders**: write `claims.py`.

```bash
pytest week-04/day-3/build -v
```

**Strategists**: rewrite `watering.html` and `pets.html`, fill in `claims.csv`, then
write `CLAIM_NOTES.md`.

```bash
python3 -m seolab.check_page /guides/pets week-04/day-3/strategy/pets.html
pytest week-04/day-3/strategy -v
```

Write pet-safety facts as sentences or list items. The checker refuses them in a table or
a `<div>`, because it cannot read those reliably. It cannot catch every unsafe sentence,
so never use it instead of checking the source yourself.

**Together, in the live hour:** the Strategist reads out three pet-safety sentences. For
each one, the Builder finds the row with the same scientific name, or says that there is
none. Nobody relies on memory.

---

## Predict-then-run

Our "rubber plant": is it listed as toxic, listed as non-toxic, or is there no listing?
Write down your answer, then look for its scientific name in the sheet.

---

## Before you close the laptop

Commit, push, fill in the signal log.

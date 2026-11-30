# Day 3 — Something worth linking to

> **By the end of today** you can rank prospects in two ways and explain why they differ
> (B), or plan something that helps readers even if nobody links to it (S).

---

## Read first

- [ ] BBC — [Guidance: links and feeds](https://www.bbc.co.uk/editorialguidelines/guidance/links-and-feeds): the key points · 8 min. This is how one large newsroom decides which links to add. Other newsrooms have their own rules
- [ ] Google — [Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): the content and quality questions · 8 min

---

## What you need to know

### Draw this first

Draw your idea in the middle of the page. Around it, draw three people who might use it.
Write what each one could do with it that they cannot do now. If you cannot think of
anything, change the idea.

### Why would an editor link to it?

The BBC says that links on its Public Service site must be **editorially justifiable**
and suit the intended audience. Its staff must check a site before linking to it. Links
can never be added there in return for cash, services or anything similar. So the
question is not "How do I get a link?" It is **"What would this give their readers?"**

### What a link gap shows

A link gap lists sites that link to competitors and not to you. A site that links to
**both** competitors may be interested in the whole topic. It is still only a lead. Check
who owns the site, who reads it, and why it added those links.

### Today's finding

| Order | First | Second | Third |
|---|---|---|---|
| Most links | `linkhub` | `couponpile` | `ownersblog` |
| Best fit | `plantdoctors` | `rentersathome` | `botanicclub` |

**The two top threes have no sites in common.** The first two sites by links are not
relevant to our readers. **Podmarsh owns the third one**, and it is still in the list by
fit, because a person marked its topic as relevant. The code cannot see who owns it, so
read the topics before you choose.

### Make something useful

You might make a tool, a guide or your own research. First ask whether it would still be
worth making **if nobody linked to it**. Then list the facts, permissions and skills you
need, and write "none" where you do not have one. If you plan a survey, get people's
consent and protect their details. Never invent results.

Quillfern's old watering chart has gone, but three sites still link to it. That suggests
that people found it useful. It does not prove that a new chart would be worth making.

---

## Exercises

**Builders**: write `linkgap.py`.

```bash
pytest week-09/day-3/build -v
```

**Strategists**: read `gap.csv` and the links to the old chart, then write
`LINK_ASSET.md`.

```bash
cd week-09/day-3/strategy && python3 show_links.py watering-chart
```

Then, from the course folder:

```bash
pytest week-09/day-3/strategy -v
```

**Together, in the live hour:** the Builder shows the three sites with the most links and
hides their names and topics. The Strategist chooses one. Then show the rest, and let
them choose again.

---

## Predict-then-run

Which is the better prospect: a directory with 400 links to your competitors, or an
advice site with three? Write down what you would need to know before choosing either.

---

## Before you close the laptop

Commit, push, fill in the signal log.

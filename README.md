# SEO From Scratch

Twelve weeks from "I have never done SEO" to finding, fixing and defending what holds a
real site back in search.

Search traffic can be lost in many places. A page may never be found, or be blocked. It
may be left out of the index, ranked below better pages, or shown and not chosen. Most SEO
advice jumps straight to keywords. This course starts by finding where a page is lost,
then teaches you to measure, fix and test. You practise on Quillfern, an invented
houseplant shop with planted faults, and finish on a real site.

---

## Who this is for

You need no SEO knowledge. There are two tracks through the same twelve weeks:

| Track | You arrive with | You leave with |
|---|---|---|
| **Builder** | Python functions, classes and modules; you can read a traceback and use git | An SEO audit toolkit that you wrote and tested, and a case study |
| **Strategist** | Python functions, loops and dicts, and git (about four weeks of Python). You like to write and make decisions | An audit report with a fix order, rewritten pages, and a case study |

Both tracks share each day's reading, the live hour, the milestone's theme and the Friday
defence. Each day folder has a `build/` lab and a `strategy/` lab: do the one for your
track. You can do both, but it will take about twice as long.

Before week 1, a short baseline interview shows you and your instructor which gaps to
watch. After this course, *AEO From Scratch* covers getting cited in AI answers.

---

## The rules

**1. The twenty-minute rule.** Stuck for twenty minutes: open the tutor. Still stuck:
bring it to the live hour. Log every stuck moment in `logs/stuck-log.md`.

**2. You may not commit a line you could not have written and cannot explain on
Friday.** For Strategists, that includes every sentence in a report.

**3. Nothing counts until the tests pass and it is pushed.**

**4. Every change needs a prediction and a measured result. Any claim about a real search
engine needs a dated source or real data.** "This will improve our ranking" is a wish.

---

## The twelve weeks

| Week | | Milestone |
|---|---|---|
| | **Beginner** | |
| 1 | [How search finds, ranks and shows a page](week-01/README.md) | Trace 12 pages to the stage that lost each one |
| 2 | [Measure before you change](week-02/README.md) | A baseline report, and your own site in Search Console |
| 3 | [What people are asking for](week-03/README.md) | A keyword map |
| 4 | [Pages that deserve the click](week-04/README.md) | Builder: on-page checks · Strategist: five rewritten pages |
| | **Intermediate** | |
| 5 | [Crawled, indexed, chosen](week-05/README.md) | A status and a reason for every URL |
| 6 | [**Architecture and internal links**](week-06/README.md) | **Project 1**: repair Quillfern's site |
| 7 | [Rendering, mobile and speed](week-07/README.md) | A fix brief that a developer can act on |
| 8 | [Products, places and languages](week-08/README.md) | Builder: three check modules · Strategist: a launch pack |
| | **Advanced** | |
| 9 | [Links and reputation](week-09/README.md) | A link plan, including offers to refuse |
| 10 | [**Scale: logs, crawl waste and site moves**](week-10/README.md) | **Project 2**: the toolkit, or an audit made with one, on an unseen site |
| 11 | [Drops, forecasts and experiments](week-11/README.md) | Builder: a test report that follows its plan · Strategist: a decision memo |
| 12 | [**Your own site**](week-12/README.md) | **Project 3**: a case study, defended, and a mock interview |

Every test runs offline, and you never need an API key or a paid tool. You need a Google
account for Search Console, and a site you are allowed to change. Choose the site before
week 2 starts.

---

## How a week works

| | |
|---|---|
| **Monday to Thursday** | One live hour, then the day's folder: read, build or write, and make the tests pass |
| **Friday** | No new content. Ship the milestone, then defend it |

Run a day's tests with `pytest week-NN/day-N/build -v` or
`pytest week-NN/day-N/strategy -v`. They fail until you have done the work. The tests
cannot check whether your judgement is good. The editor and the Friday defence do that.

---

## What is in the repo

| Path | What it is |
|---|---|
| `seolab/` | Given code: the offline web, the robots.txt matcher and **the bench**, a small search engine you can read |
| `seolab/web/` | Quillfern, two competitors, a magazine and a forum, as HTML |
| `seolab/web2/` | More pages and faults, on top of `web/`, for weeks 4 to 6 |
| `seolab/site_facts.py` | Week 10: the facts about every URL on a site. It does not judge them |
| `seolab/live.py` | Week 12: copies a few pages of your own site, with permission. No test uses the network |
| `seolab/facts/` | The facts that pages may use. **The pet-safety facts are real.** Read its README first |
| `seolab/data/` | Results pages, keyword sources, search data and project files. **All of it is invented** |
| `seolab/recorded.py` | Week 7's recorded pages: before scripts run, then on a phone and on a computer |
| `seolab/check_page.py`, `repair_check.py`, `markup_check.py` | Checks for week 4's pages, Project 1 and week 8's markup. They cannot judge whether a page is true or useful |
| `week-01/` … | One folder per week |
| `ai/` | The AI roles. Read `ai/README.md` first |
| `logs/` | Your baseline, your stuck log and your signal log |
| `SETUP.md` | Day zero |
| `CUT_LIST.md` | What this course does not teach, and why |
| `SOURCES.md` | What to read, and what to ignore |

**The bench is not Google.** It helps you explain how a page was lost, under rules you can
read. Its results never predict a real ranking.

Start with `SETUP.md`.

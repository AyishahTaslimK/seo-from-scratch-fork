# Week 6 — Concept fence

## Allowed

**Everything from weeks 1 to 5**, plus:

- Click depth, orphans, unreachable pages and site trees
- Internal PageRank, damping and stuck pages
- Link text, scripted links, and the same text for different pages
- Filters, parameter order, empty choices, and stopping unneeded crawling
- Paginated pages that are their own canonicals
- **In Project 1:** changes to pages, links, canonicals, robots.txt, the sitemap and the
  pretend server's settings, on a copy of Quillfern
- **Builders:** Beautiful Soup edits, `shutil`, `pathlib`, `json`, `itertools.product`,
  `math.factorial`
- **Strategists:** editing HTML, JSON, XML and robots.txt in the copy

## Not yet

JavaScript rendering and speed (week 7) · structured data, including breadcrumb markup
(week 8) · links from other sites (week 9) · crawl budget and server logs (week 10) ·
claims about what caused a change (week 11) · changes to a real site (week 12)

---

## Why you may not use a PageRank library

A library would give you a set of numbers that add up to 1 in one line. You would never
notice that the formula in the original paper does not, even though the paper says it
does. Doing one round by hand also shows why menu pages rank so high, and why that does
not make them valuable. After this week, use a library if you like.

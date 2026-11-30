# Week 5 — Concept fence

## Allowed

**Everything from weeks 1 to 4**, plus:

- robots.txt, robots meta tags and X-Robots-Tag, and rules for one named crawler
- `noindex`, `nosnippet`, `data-nosnippet`, `max-snippet`
- `Google-Extended`, and the Search generative AI control
- 404, 410, 429, 5xx, soft 404s, chains, loops, and irrelevant redirects
- Canonicals as signals, and checks on the page that a canonical names
- Sitemaps, `lastmod`, page indexing reasons, and inspected pages
- **Builders:** `xml.etree.ElementTree` on a sitemap you trust
- **Strategists:** audits with one row for each cause, an owner and a check

## Not yet

Changing site structure or filters, or carrying out repairs on Quillfern (week 6) ·
JavaScript rendering (week 7) · hreflang (week 8) · crawl budget and server logs (week
10) · asking for mass removals in Search Console (cut) · writing robots.txt rules for
other companies' AI crawlers (*AEO From Scratch*)

---

## Why you may not block a page that has a noindex

It feels safer to use both, but the block cancels the `noindex`. A crawler that may not
fetch a page cannot read its rules. If other pages link to the URL, it may still appear
in results. To keep a public page out of results, let crawlers fetch it and read the
`noindex`. To keep a page private, use a login.

# Sources

Chosen by the librarian rule: an official source for how something works, a source with
good judgement for what to do about it, and nothing that sells the answer without saying
so. Three or four a week, not ten.

**Search documentation changes often.** We checked these links on 30 November 2026.
Before you quote one, check [Google's documentation updates](https://developers.google.com/search/updates)
for later changes, and give the date you read it. In 2026, some of Google's crawling
pages moved to a new section of the site, so older links may redirect.

Google's pages are the best source for what Google *says* it does. They do not
independently check that it does it.

Need something that is not here? `ai/librarian.md`.

---

## The ones worth reading twice

| Read | Why |
|---|---|
| [In-depth guide to how Google Search works](https://developers.google.com/search/docs/fundamentals/how-search-works) | The stages that this whole course is built on |
| [What are impressions, position and clicks?](https://support.google.com/webmasters/answer/7042828) | What the numbers in every report actually count |
| [Search Quality Rater Guidelines](https://guidelines.raterhub.com/searchqualityevaluatorguidelines.pdf) | How people judge results: intent in week 3, and page quality in week 4 |
| [Latest documentation updates](https://developers.google.com/search/updates) | How to find out that something you learned is out of date |

---

## Week 1 — How search finds, ranks and shows a page

| Read | Why |
|---|---|
| [In-depth guide to how Google Search works](https://developers.google.com/search/docs/fundamentals/how-search-works) | Google's three stages. We split the last one in two |
| [How HTTP status codes affect Google's crawlers](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) | What each kind of status means to a crawler |
| [SEO link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) | What counts as a crawlable link |
| [Build and submit a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) | Size limits, and which tags Google ignores |
| [A guide to Google Search ranking systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide) | Link analysis, and why one site rarely fills the page |
| [Our principles for ranking results](https://developers.google.com/search/docs/ranking/principles-for-ranking-results) | Google's account of itself. Read it as that |
| [Visual elements gallery](https://developers.google.com/search/docs/appearance/visual-elements-gallery) | The names of the parts of a results page |
| [AI features and your website](https://developers.google.com/search/docs/appearance/ai-features) | Google's statement that AI features need nothing extra |

**Extra:** the abstract of [The Anatomy of a Large-Scale Hypertextual Web Search Engine](https://research.google/pubs/the-anatomy-of-a-large-scale-hypertextual-web-search-engine/),
the 1998 paper that presented Google and describes PageRank. Week 6 returns to it.

**Ignore for now:** lists of "200 ranking factors", and anyone who promises a ranking.

## Week 2 — Measure before you change

| Read | Why |
|---|---|
| [Performance report](https://support.google.com/webmasters/answer/7576553) | The four numbers, and property and page grouping |
| [What are impressions, position and clicks?](https://support.google.com/webmasters/answer/7042828) | How position is worked out. Ads do not take a position |
| [A deep dive into performance data filtering and limits](https://developers.google.com/search/blog/2022/10/performance-data-deep-dive) | Why searches are missing. It is from 2022, so check its limits against the next two |
| [About Search Console data](https://support.google.com/webmasters/answer/96568) | Delays, time zones and missing rows |
| [Export data](https://support.google.com/webmasters/answer/12919797) | The 1,000-row limit, and missing values saved as zero |
| [Debugging drops in Google Search traffic](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops) | How to compare periods |
| [Improving SEO with a bubble chart](https://developers.google.com/search/docs/monitor-debug/bubble-chart-analysis) | Looking at several measures together |

**For setup:** [add a property](https://support.google.com/webmasters/answer/34592) ·
[verify that you own it](https://support.google.com/webmasters/answer/9008080).

**Ignore for now:** the Search Console API, and "average click rate by position" charts.
Those rates mix different searches and results pages.

## Week 3 — What people are asking for

| Read | Why |
|---|---|
| [Search Quality Rater Guidelines](https://guidelines.raterhub.com/searchqualityevaluatorguidelines.pdf), sections 12.7 to 12.7.5 | User intent, including searches with several intents. We checked the edition dated 11 September 2025. Raters' scores do not set where a page ranks |
| [SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) | The words readers may use, and how to organise a site |
| [About Google Trends data](https://support.google.com/trends/answer/4365533) | Why 100 is not a number of searches |
| [Keyword Planner's historical metrics](https://support.google.com/google-ads/answer/3022575) | What "volume" counts. You do not need an account |
| [A guide to Google Search ranking systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide) | How Google deals with words and meaning |

**Ignore for now:** "keyword difficulty" scores. Each tool works them out in its own way.

## Week 4 — Pages that deserve the click

| Read | Why |
|---|---|
| [Influencing title links](https://developers.google.com/search/docs/appearance/title-link) | Where title links come from. There is no maximum length |
| [Control your snippets](https://developers.google.com/search/docs/appearance/snippet) | Where snippets come from |
| [Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) | E-E-A-T, and no preferred word count |
| [Search Quality Rater Guidelines](https://guidelines.raterhub.com/searchqualityevaluatorguidelines.pdf), sections 2.3 and 3.4 | Topics where mistakes can do harm, and trust |
| [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies) | Keyword stuffing, scaled content abuse and doorway abuse |
| [Using generative AI content](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content) | AI can be wrong, so check titles, descriptions and alt text too |
| [Image SEO best practices](https://developers.google.com/search/docs/appearance/google-images) · [W3C: decorative images](https://www.w3.org/WAI/tutorials/images/decorative/) | Good alt text, and when it should be empty |
| [ASPCA: toxic and non-toxic plants](https://www.aspca.org/pet-care/aspca-poison-control/toxic-and-non-toxic-plants) | The source for every pet-safety fact. Match the scientific name |

**Ignore for now:** word-count targets, "keyword density", and pet-safety lists that do
not give scientific names.

## Week 5 — Crawled, indexed, chosen

| Read | Why |
|---|---|
| [Introduction to robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro) · [How Google interprets it](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) | What it can do, what it cannot, and which rule wins |
| [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) | The robots.txt standard. Compare it with Google's page (optional) |
| [Block indexing with noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing) · [Robots meta tag](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag) | Why crawlers must be able to read a `noindex` |
| [HTTP status codes](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) · [Troubleshoot crawling errors](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors) · [Redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects) | Real and soft 404s. The 404 advice was expanded on 27 November 2026 |
| [Specify a canonical URL](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) · [Fix canonicalization issues](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting) | Signals, not commands |
| [Controls for generative AI](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) | What each control covers. Added on 24 November 2026 |
| [Build and submit a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) | What to include, and when Google uses `lastmod` |
| [Page indexing report](https://support.google.com/webmasters/answer/7440203) · [URL Inspection](https://support.google.com/webmasters/answer/9012289) | What each reason means, and what a live test cannot show |

**Ignore for now:** services that promise to get your pages indexed.

## Week 6 — Architecture and internal links

| Read | Why |
|---|---|
| [Ecommerce site structure](https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure) | How links help Google understand a site |
| [SEO link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) | Links that can be crawled, and useful link text |
| [The Anatomy of a Large-Scale Hypertextual Web Search Engine](https://research.google.com/pubs/archive/334.pdf), section 2.1 | PageRank, from 1998. Check whether its ranks add up to one |
| [A guide to Google Search ranking systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide) | Google says that PageRank has changed a lot, and is one of many signals |
| [Faceted navigation](https://developers.google.com/crawling/docs/faceted-navigation) | How to manage crawling of filter URLs |
| [Pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading) · [URL structure](https://developers.google.com/search/docs/crawling-indexing/url-structure) | Each page of a list is its own canonical |

**Ignore for now:** "PageRank sculpting", and any fixed number of internal links.

## Week 7 — Rendering, mobile and speed

| Read | Why |
|---|---|
| [JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) · [Fix lazy-loaded content](https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading) | Rendering, and why a `noindex` may stop a script from running |
| [Mobile-first indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing) | What the phone version needs to have |
| [Web Vitals](https://web.dev/articles/vitals) · [How the limits were chosen](https://web.dev/articles/defining-core-web-vitals-thresholds) | What to measure, the limits and the 75th percentile |
| [Understanding page experience](https://developers.google.com/search/docs/appearance/page-experience) | There is no single signal, and good results do not guarantee a top position |
| [Optimize LCP](https://web.dev/articles/optimize-lcp) | The four parts. The shares are guidelines, not strict rules |
| [Lab and field data](https://web.dev/articles/lab-and-field-data-differences) | Why the results differ, and which to use to choose what to fix |
| [Chrome UX Report API](https://developer.chrome.com/docs/crux/api) | The rolling 28-day window (optional) |
| [Business impact of Core Web Vitals](https://web.dev/case-studies/vitals-business-impact) | **Success stories chosen to make a point.** They do not predict your results |

**Ignore for now:** any single speed score, and "your site must score 100".

## Week 8 — Products, places and languages

| Read | Why |
|---|---|
| [Structured data features](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) · [General guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) · [Introduction](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) | What exists today, and the rules for all of it |
| [Merchant listing](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing) · [Product snippet](https://developers.google.com/search/docs/appearance/structured-data/product-snippet) · [Product variants](https://developers.google.com/search/docs/appearance/structured-data/product-variants) | Required fields. Product markup changed several times in 2026 |
| [Breadcrumb](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb) · [LocalBusiness](https://developers.google.com/search/docs/appearance/structured-data/local-business) | Required fields |
| [Review snippet](https://developers.google.com/search/docs/appearance/structured-data/review-snippet) | Why a business cannot get stars for its reviews of itself on its own site |
| [How Google ranks local results](https://support.google.com/business/answer/7091) | Relevance, distance and popularity. Nobody can pay for a better ranking |
| [Business Profile guidelines](https://support.google.com/business/answer/3038177) · [Get more reviews](https://support.google.com/business/answer/3474122) · [Maps content policy](https://support.google.com/contributionpolicy/answer/7400114) | Names, reviews, and why you must never offer anything for one |
| [CMA: fake reviews guidance](https://www.gov.uk/government/publications/fake-reviews-cma208) | UK consumer law. **We checked only its summary page.** Other countries have their own laws |
| [Localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions) · [Multi-regional sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) | hreflang, return links, URLs, and why not to redirect people automatically |
| [Rich Results Test](https://search.google.com/test/rich-results) · [Schema Markup Validator](https://validator.schema.org/) | Two tests that answer different questions. Neither one proves that a price is true |
| [Ofcom: numbers for drama](https://www.ofcom.org.uk/phones-and-broadband/phone-numbers/numbers-for-drama) | Where the invented shops' phone numbers come from |

**Ignore for now:** articles that still recommend FAQ markup for its rich result. Google
[stopped showing it on 7 May 2026](https://developers.google.com/search/updates).

## Week 9 — Links and reputation

| Read | Why |
|---|---|
| [Qualify your outbound links](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) | `sponsored`, `ugc` and `nofollow` |
| [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies) | Link spam, site reputation and expired domains. **Read the EEA section too** |
| [Links report](https://support.google.com/webmasters/answer/9049606) | It shows a sample, and does not say which links have `nofollow` |
| [Manual actions](https://support.google.com/webmasters/answer/9044175) · [Disavow links](https://support.google.com/webmasters/answer/2648487) | What "unnatural links" means, and why most sites do not need to disavow any |
| [BBC: links and feeds](https://www.bbc.co.uk/editorialguidelines/guidance/links-and-feeds) | **An independent view.** How one newsroom decides which links to add. Use this official page, not a copy |
| [ASA: recognising ads](https://www.asa.org.uk/advice-online/recognising-ads-social-media.html) | Telling people about payments and gifts. This is UK guidance. Other countries have their own rules |

**Ignore for now:** link scores, lists of sites that sell posts, and outreach templates.

## Week 10 — Scale: logs, crawl waste and site moves

| Read | Why |
|---|---|
| [Verify Google's requests](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests) · [Overview of crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/overview-google-crawlers) | IP ranges, DNS in both directions, and why "from Google" does not mean "Googlebot" |
| [Optimize your crawl budget](https://developers.google.com/crawling/docs/crawl-budget) · [Crawl Stats report](https://support.google.com/webmasters/answer/9679690) | **Who does not need them.** Many sites don't |
| [Site moves](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) · [Change of Address](https://support.google.com/webmasters/answer/9370220) | Maps, redirects and timing, and why not to use the tool for a move within one site |
| [The art of redirection](https://insidegovuk.blog.gov.uk/2014/02/11/the-art-of-redirection/) · [Mapping and user needs](https://insidegovuk.blog.gov.uk/2014/07/09/mapping-and-user-needs-best-practice/) · [No link left behind](https://gds.blog.gov.uk/2012/10/11/no-link-left-behind/) | **An independent view.** The UK government moved many sites. These posts are from 2012 and 2014, so use Google's pages for today's rules |
| [Debugging traffic drops](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops) | Technical issues can affect a whole site or a few pages |

**Ignore for now:** "crawl budget" advice for small sites, and tools that verify a crawler
by its name.

## Week 11 — Drops, forecasts and experiments

| Read | Why |
|---|---|
| [Debugging traffic drops](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops) · [Core updates](https://developers.google.com/search/docs/appearance/core-updates) | Possible causes, and how long to wait after an update ends |
| [Search Status Dashboard](https://status.search.google.com/summary) · [Data anomalies](https://support.google.com/webmasters/answer/6211453) | Dates for updates and reporting faults. A date that fits is not proof |
| [Forecasting: Principles and Practice, chapter 5](https://otexts.com/fpp3/toolbox.html) | Simple forecasts, and testing them on data they have not seen. Skip the R code |
| [Testing websites safely](https://developers.google.com/search/docs/crawling-indexing/website-testing) | Cloaking, canonicals, redirects and how long to test |
| [What is SEO testing?](https://www.searchpilot.com/resources/blog/what-is-seo-split-testing) | Why tests split pages. **SearchPilot sells SEO tests**, so use it for the method, not its results |
| [How Not To Run an A/B Test](https://www.evanmiller.org/how-not-to-run-an-ab-test.html) | **An independent view** on looking early. Its rates are for a different test from ours |
| [Inferring causal impact](https://research.google/pubs/inferring-causal-impact-using-bayesian-structural-time-series-models/) | Another way to use control data. This course does not build it. Read the summary |

**Ignore for now:** before-and-after charts used as proof, and any test without a plan
written before it started.

## Week 12 — Your own site

| Read | Why |
|---|---|
| [Owners, users and permissions](https://support.google.com/webmasters/answer/7687615) | Ask only for the access you need |
| [Do you need an SEO?](https://developers.google.com/search/docs/fundamentals/do-i-need-seo) | Read it as the owner. Nobody can guarantee a top ranking |
| [URL Inspection](https://support.google.com/webmasters/answer/9012289) | Why the indexed result and the live test answer different questions |
| [Rich Results Test](https://search.google.com/test/rich-results) | A check for some markup, but not a promise |
| [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) · [Ask Google to recrawl](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl) | Why changes take time, and asking again does not help |
| [Postmortem culture](https://sre.google/sre-book/postmortem-culture/) | **A view from outside SEO**, but still from Google. How its engineers write about mistakes without blaming people |

**Ignore for now:** case studies that use a rise as proof of its cause.

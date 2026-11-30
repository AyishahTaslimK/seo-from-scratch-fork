# Day zero

About an hour, plus any wait for your site to be verified. Do it before week 1, not on
Monday morning.

---

## 1. Python 3.12 or newer

```bash
python3 --version
```

## 2. Your own repository

Make your own copy of this repository on GitHub (**Use this template**), then clone it:

```bash
git clone https://github.com/YOUR-USERNAME/seo-from-scratch.git
cd seo-from-scratch
```

**Your copy may be public.** Never commit Search Console exports, search terms, click
counts or anything else private from a real site. If you can, make your copy private.

## 3. The environment

```bash
python3 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
```

The last command lets you import `seolab` from any week's folder.

## 4. Check it

```bash
python3 check_setup.py
pytest seolab
pytest week-01
```

Every line of `check_setup.py` should say OK, except the one about your baseline.
`pytest seolab` should pass, because that code is given. `pytest week-01` should fail,
because you have not done the work yet.

## 5. Meet the bench

```bash
python3 -m seolab.bench page https://quillfern.example/plants
python3 -m seolab.bench search "monstera plant"
```

Before Monday, read the long comment at the top of `seolab/bench.py`. It explains every
rule and says where each one comes from.

## 6. Your baseline interview

Open a fresh chat with any capable AI. Paste the whole of `ai/advisor.md`. Answer its
questions honestly. It will ask for your track first. At the end it prints a `BASELINE`
block. Copy its answers into `logs/baseline.md`, replacing the bracketed parts, and push.

## 7. Your own site, for week 12

You need a site you may change: your own, an employer's or client's with **written
permission**, or one your instructor provides. Choose it before week 2. **It must be
verified by the Friday of week 2.**

1. Open [Google Search Console](https://search.google.com/search-console) and
   [add the site as a property](https://support.google.com/webmasters/answer/34592). **Do
   this as soon as you can.** Google starts collecting data when a property is added,
   even before it is verified.
2. Choose its type:
   - **Domain property** covers every subdomain, and both http and https. You usually
     need to verify it with a DNS record, and a new record can take two or three days to
     start working.
   - **URL-prefix property** covers only addresses that start with exactly what you
     enter. It can be verified in more ways, such as an HTML file.
3. [Verify that you own it](https://support.google.com/webmasters/answer/9008080). For
   someone else's site, the owner should verify it and give you access. Never ask for
   their password.

A new property can take up to a week to show data. A quiet site may show nothing for
longer. That is fine: you will learn to report what you cannot know.

## 8. What you do not need

- **An API key.** The course only uses files you can export yourself.
- **Google Keyword Planner.** It asks for billing details before you can use even its
  basic features, and this course never needs it. Do not enter payment details for this
  course.
- **A paid SEO tool.** `CUT_LIST.md` says why.

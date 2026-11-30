# Quillfern's keyword map

<!--
Copy your finished clusters.csv from day 3 into this folder, replacing the one here. Then
run "python3 show_pages.py". For each group, it shows the pages that appeared in search
and how many impressions each one had. For a group with no pages, look for one that
exists but is lost:
    python3 -c "from seolab.fakeweb import FakeWeb; print(*FakeWeb().files('quillfern.example'), sep='\n')"
    python3 -m seolab.bench page URL

Fill in KEYWORD_MAP.csv, with one row for each group:
  group   the group's name, as in clusters.csv
  intent  learn, buy, visit, go or mixed (as on day 1, for the group's main search)
  page    the ONE path that should answer this group, such as /plants/easy. For a new
          page, choose a path. Leave it empty only when the action is "skip"
  action  keep   this page is the right one
          fix    the page exists, but a stage before ranking loses it
          merge  several pages compete: move what is useful into this one
          new    no page exists, and we should make one
          skip   this group is not worth a page of its own now
  note    why (five words or more)
Two groups may share a page only if both notes explain it. Then write:
  ## The gaps       all five groups with no page, what you found, and what you would do
                    about each one (80+ words)
  ## The competing pages  the two groups with competing pages. Say which page wins in
                    each one, and what happens to the others. Two pages with
                    different jobs can both stay (80+ words)
  ## What the map leaves out  two things about the business that it cannot show
                    (40+ words)
Delete this comment when you are done.
-->

## The gaps

## The competing pages

## What the map leaves out

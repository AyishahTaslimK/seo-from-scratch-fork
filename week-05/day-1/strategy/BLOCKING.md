# The right control for each page

<!--
The owner wants something different for each of these eight pages. Choose one control:
  login        people must sign in. This is the only one that keeps a page private
  noindex      crawlers may read it, but it must not appear in results. It must not be
               blocked in robots.txt
  robots.txt   crawlers must not fetch it. Its address may still appear in results
  404 or 410   the page has gone, and nothing replaces it
  none         it should be found. Remove whatever is in the way
  /trade            anyone with the link may read it, but it must not be in results
  /wholesale        it has confidential prices, for invited partners only
  /staging/home     a preview of the new home page, for staff only
  /basket           each visitor has their own, so crawling it is a waste. Nobody minds
                    if its address appears in results
  /guides/repotting a finished guide that people should be able to find
  /plants/peace-lily  a plant that is on sale
  /catalogue        the printed catalogue ended, and nothing replaced it
  /guides/care-sheet  for customers who have the link, but not for search results
Look at each page's current state first:
    python3 -m seolab.bench --web2 page https://quillfern.example/trade
  ## The controls      a table: Page, Now, Control, Why. In "Now", say what you saw (three
                       words or more). Give your reason in "Why" (six words or more)
  ## Blocked is not hidden  why /trade's current set-up cannot work, and the order in
                       which you would change it (60+ words)
  ## Private needs a lock  why neither robots.txt nor noindex protects /wholesale, and
                       what robots.txt tells people about it (50+ words)
Delete this comment when you are done.
-->

## The controls

| Page | Now | Control | Why |
|---|---|---|---|

## Blocked is not hidden

## Private needs a lock

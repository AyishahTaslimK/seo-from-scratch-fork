# Field data verdicts

<!--
seolab/data/week7/summary.csv gives three numbers at the 75th percentile (p75) for each
template and device: LCP and INP in milliseconds, and CLS. It also gives the number of
loads and the average LCP. All of it is invented.
  Good:  LCP 2500 or less, INP 200 or less, CLS 0.1 or less
  Poor:  LCP over 4000,   INP over 500,   CLS over 0.25
  ## By hand           eight page loads had these LCPs, in milliseconds:
                         900, 4100, 1200, 1500, 1000, 3900, 1100, 1300
                       Sort them. Give the p75 (the 6th value) and the average. Explain
                       the difference between them (40+ words)
  ## The verdicts      a table with all nine rows: Template, Device, Verdict, Problem
                         Verdict  pass, fail, or too few. It is a pass if all three
                                  numbers are good. With fewer than 75 loads, it is too
                                  few (that is our limit, not Google's)
                         Problem  the metric that fails: LCP, INP or CLS. Otherwise, none
  ## What the average hid  compare the product pages on phones using the average and the
                       p75, and say what a real visitor might notice (60+ words)
  ## What this does not promise  what good Core Web Vitals do and do not mean for
                       Google's rankings, and why we did not judge the gift page
                       (60+ words)
Delete this comment when you are done.
-->

## By hand

## The verdicts

| Template | Device | Verdict | Problem |
|---|---|---|---|

## What the average hid

## What this does not promise

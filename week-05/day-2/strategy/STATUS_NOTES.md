# Twenty URLs

<!--
Fill in fixes.csv for all 20 URLs. Look at each one first:
    python3 show_status.py /spring-sale
  seen    the first of these that fits: loop, gone (404 or 410), server error, soft 404
          (a 200 page that says there is nothing here), redirect to home, chain (two or
          more redirects), redirect (one) or ok
  fix     none          the status is right. It may still have another kind of problem
          remove links  it has gone, as it should have. Stop linking to it
          fix server    the server is failing
          return 404    it has no replacement, so return a real 404 or 410
          redirect      go straight to the page that replaces it, with a 301
  target  for "redirect", the path it should go to. Leave it empty for anything else
  why     six words or more
Then write:
  ## A polite page that lies  why a 200 that says "not found" is a problem, and why the
                         home page is not a good place to send people (60+ words)
  ## Not every 404 is a fault one 404 you would leave alone, one whose links you would
                         fix, and why you would not block either one (50+ words)
  ## Who does the work   for three different fixes, who would do each one, and what
                         you would check afterwards (40+ words)
Delete this comment when you are done.
-->

## A polite page that lies

## Not every 404 is a fault

## Who does the work

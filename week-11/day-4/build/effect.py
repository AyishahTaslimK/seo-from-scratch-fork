# Day 4 - compare with control pages, and ask what chance alone could do.
#
# rows come from test_weeks.csv: page, pair, group ("test" or "control"), week and
# clicks. Every value is text. before and after are lists of weeks. Every page has a row
# for every week, and every pair has one page in each group.
#
#   mean(values) -> float
#
#   changes(rows, before, after) -> {page: number}
#       log((average weekly clicks after + 1) / (average weekly clicks before + 1)), using
#       math.log. Adding 1 avoids dividing by 0. A log makes doubling and halving equal in
#       size.
#
#   pair_differences(rows, before, after) -> list
#       The test page's change minus the control page's change, for each pair, in order
#       of pair NUMBER (so 2 comes before 10). Each test page is only compared with the
#       control page that was chosen for it before the test.
#
#   percent(value) -> float
#       Turns a log value back into a percentage, with one decimal place: 100 x (exp(value) - 1).
#
#   before_after(rows, before, after) -> float
#       The wrong way to measure an effect, so that you can compare it. Use the test
#       pages only: the change in their average total clicks for each week, as a
#       percentage, with one decimal place.
#
#   p_value(differences, null=0.0, flips=1000, seed=11) -> float
#       If the real effect were `null` (a log value), how often would chance give a
#       result as big as ours? Take null away from each difference. The size of their
#       average, without its sign, is "observed". Then, `flips` times, multiply each one
#       by 1 or -1 at random, and find the size of the average. Use random.Random(seed).
#       Count each one that is at least observed (allow 1e-12 for rounding).
#       Return (1 + count) / (1 + flips).
#       If the effect is `null`, either page in a pair could have been the test page.
#       Changing a sign swaps them.
#
#   interval(differences, level=0.05) -> (low, high) or None
#       Try each whole percentage from -40 to 40. Keep it if p_value, with a null of
#       log(1 + percentage / 100), is at least level. Return the lowest and highest kept,
#       or None if there are none. These are the effects that the data does not rule out.
#
#   false_alarms(looks, flips=2000, seed=11) -> {"last", "any"}
#       looks is a list of lists of pair differences: one for after the first week, one
#       for after the first two weeks, and so on. There is no real effect. For each flip,
#       choose one set of random signs and use it for EVERY look. Find the size of each
#       look's average. A look's limit is number int(0.95 x flips) in its sorted sizes
#       (counting from 1). A size above the limit is a false alarm. Return two
#       percentages of the flips, with one decimal place:
#         "last"  there is a false alarm at the last look
#         "any"   there is a false alarm at one or more looks

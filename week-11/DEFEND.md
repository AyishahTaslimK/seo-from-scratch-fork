# Week 11 — Friday defence

Forty minutes. It starts with a result the student has not seen.

---

## Phase 0 — Live (5 min)

Give the student a rule: *"The smallest effect worth shipping is +5%."* Then read out one
interval, such as −3% to +4%, +2% to +15% or −4% to +11%. They decide whether to ship,
stop or run again, and say why. Use different numbers for each student. The answers here
are stop, ship and run again.

## Phase 1 — Explain (10 min)

1. *"Clicks fell after the core update, so the update did it."* — mobile guides fell first,
   in the week of 2 November. The update began on the 10th. The template fits better, but
   we must look at the pages before we call it the cause.
2. *"Overall CTR went up. Are our titles better?"* — the mix of pages changed. Guides have
   a lower CTR, and are now a smaller share of impressions.
3. *"All four checks were inside your range. Is it 100% reliable?"* — no. Four tests are
   too few to say how often it will be right.
4. *"The test shows +4.9%. Why not ship?"* — the interval includes 0, and goes above 5%.
   The rule we wrote before the test says to run again. The best question of the week.
5. *"The interval includes 0, so the change does nothing. Right?"* — no. The data does not
   rule out a useful gain of up to 12%, or a small loss.

## Phase 2 — Mutate (10 min)

- *"The smallest effect worth shipping is now 15%."* What happens to the decision? (It
  becomes "stop", because all of the interval is below 15%.) Can we make that change
  **now**? (No. We have seen the result, so it could only be used in the next plan.)
- *"Check every day, not every week."* What happens to false alarms? (The chance usually
  goes up, because there are more chances to stop. These daily looks share a lot of data,
  so we would need to measure it for this test. We cannot simply multiply.)

## Phase 3 — Debug (10 min)

| Seed | Break | Probes |
|---|---|---|
| Easy | `seasonal` starts one week too early | Each week uses the wrong week of last year |
| Medium | `backtest` gives the method the eight weeks that it must forecast | A test must not see the answers. This one also compares the forecast with the wrong weeks |
| Medium | `compare` expects the clicks from `before`, and ignores last year | The whole fall looks unexplained |
| Nasty | `pair_differences` uses the control page with the lowest change, from its own pair and the pairs on either side | It raises no error, and every page is a real control page. But it chooses them **after** seeing the results. The effect becomes **+17.4%, with an interval of +12% to +24%**, and the rule says **ship**. We planted no effect. Even in the placebo period, it says +14.8% (+7% to +23%) |

**Strategists** debug this claim: *"Titles caused 12.7% more clicks. The test was 95%
certain, so we expect 12.7% on every page next year."* There are at least four mistakes.
(12.7% includes the season, and the effect compared with control pages is 4.9%. The
interval includes 0. 95% is not the chance that the claim is true. The result is only
about these pages and weeks.)

The **Nasty** one: the numbers look strong, and the report follows the rule. The mistake
was made before the report. Saving the groups before the test starts, and checking a
placebo period, both help to find it.

---

## Scoring

| Phase | 5 | 3 | 1 |
|---|---|---|---|
| **Live** | Uses the rule on the whole interval | Gets there after a hint | Uses only the middle number |
| **Explain** | Separates what fits, what a test supports and what is unknown | Does it when asked | Says that a date proves a cause |
| **Mutate** | Will not change the rule after the result | Finds the new answer | Changes the rule for this test |
| **Debug** | Asks when the control pages were chosen | Finds it | Trusts the big effect |

A pass is at least 3 in every phase. **A student who would change a rule to ship a result
must repeat Phase 2.**

---

## Instructor: framing week 12

> **You can now say what a test supports. Next, you change a real site.** In one week, you
> can prove that your change is live. You cannot prove that it helped, so your case study
> keeps the two apart. Next week, "not known yet" is a real answer.

# GATES-ACT five-minute defense script

The organizer confirms an online final defense but does not publish its duration. This script targets
approximately 4 minutes 45 seconds, matching the official five-minute video ceiling. Slides 11–15 are
appendices for questions.

## Slide 1 — GATES-ACT

Neural organ-on-chip and microelectrode-array assays create a dose-by-time grid. Every cell costs a
measurement, but the laboratory rarely needs every cell equally. GATES-ACT asks a narrow question:
given what we have measured so far, which scheduled dose-time response should we measure next?

## Slide 2 — The laboratory decision

Our benchmark has eight dose ranks across four assay days. The fixed budget observes one vehicle and
three treated cells per day, so the policy sees 16 of 32 response cells. It never sees a future day.
The goal is to protect biologically meaningful effects while predicting the hidden responses well
enough to guide the next measurement.

## Slide 3 — Conditional maximum variance

At each day, the vehicle anchor is required. The algorithm then chooses the treated cell with the
largest conditional posterior variance per unit cost. After each choice, it updates the covariance
before selecting the next cell, so a batch does not waste measurements on redundant points. Equal
costs reduce this to conditional maximum variance. This is different from always selecting the highest
dose.

## Slide 4 — Offline replay

This is an offline evaluation replay from frozen held-out outputs. Blue cells were already visible.
Green cells are the current selection. Future cells remain hidden. We selected this TCEP example by a
fixed rule: the largest positive round-two recall difference against the fixed sentinel in the Tipping
held-out cohort, with ties resolved by run identifier. At round two, the adaptive policy protects the
effects that the fixed sentinel misses. This example illustrates the mechanism. The headline result
comes from all 76 groups.

## Slide 5 — Verified results

Across 76 held-out external compound groups, conditional maximum variance reaches 97.87 percent
group-weighted protected recall and a hidden-response NRMSE of 0.334. The recall gain is 2.46 points
over fixed sentinels and 1.67 points over random acquisition, with paired intervals above zero. The
advantage over maximin and our risk-sensitive variant remains unresolved. Precision is only 32.04
percent, so the system protects effects conservatively and generates false-positive effect calls.

## Slide 6 — Release gate

The model produced three candidate validation stops. Two were unsafe. The one-sided 95 percent upper
bound on unsafe-stop risk is 98.3 percent. We therefore disable early stopping. The released action is
COMPLETE or ABSTAIN. In the Domoic Acid replay, the candidate stopping rule would stop at day seven,
but the release gate rejects that automation. We show this failure because trust depends on preserving
negative evidence.

## Slide 7 — Nonmonotonic biology

Rockley and colleagues provide a useful external warning, not a GATES validation test. Their candidate
Y increased burst activity at one and three micromolar, then showed suppression at ten micromolar and
network disintegration at higher doses. A generic high-dose-first screen can miss lower-dose
excitation. Our canonical selector does not assume monotonicity, but the example motivates broad dose
coverage and explicit uncertainty.

## Slide 8 — Laboratory value today

Today the system supports measurement prioritization at a scheduled assay day. It reports which cells
were observed, which remain hidden, what it recommends next, and whether uncertainty requires
abstention. We do not claim physical well savings or session savings. The release manifest records zero
actual session savings because the replay hides existing measurements rather than proving a new plate
allocation.

## Slide 9 — Validation boundary

We searched specifically for independent neural-MEA dose-time data. No public source met the frozen
contract for per-well identity, multiple concentrations, four repeated times, matched controls, and
multiple biological experiments. Kapucu and Pavlinek support partial stress tests. Bradley lacks public
replicate-level rows. Rockley supplies a failure mode. The correct status is no eligible independent
confirmation data found.

## Slide 10 — Contribution

GATES-ACT contributes a reproducible method for choosing the next longitudinal neural-assay
measurement under a fixed observation budget. It improves protected effect recall over fixed and
random schedules, exposes uncertainty and hidden information, and fails closed when stopping evidence
is unsafe. The next scientific step is already frozen: evaluate once on a genuinely independent,
row-level dose-time release without revising the policy.

## Shortening plan

For a three-minute slot, omit slide 7, combine slides 8 and 9, and state only the fixed-sentinel and
random comparisons. For a seven-minute slot, add appendix slides 12–14 after slide 9.


# Does a job-training policy still work when applicants arrive in a different order?

**Proposed contribution • JTPA simulation study • No empirical results yet**

Imagine there is one place left in June. Today's applicant is expected to gain $1,000 from an offer. One more applicant will arrive. If that person has a 50% chance of gaining $3,000 and otherwise gains nothing, waiting is worth $1,500. If the chance falls to 20%, waiting is worth $600. The same offer switches from a poor use of the seat to a good one.

## What we add

[Adusumilli, Geiecke and Schilter, Section 5.2](https://arxiv.org/pdf/1904.01047#page=32) find large simulated gains from using time and budget. We ask how much of that advantage survives when a policy learns the wrong seasonal pattern. We hold the annual applicant pool, arrival slots, costs, estimated benefits and budget fixed. We move whole applicant records between slots. This isolates the effect of ordering under the explicit assumption that moving someone in time leaves their cost and potential earnings unchanged.

Our key comparison gives **both** policies the budget and time remaining. This lets both pace spending. Training on shuffled years removes predictable links between month and applicant type. A policy that only observes applicant characteristics would lose both pacing and seasonality at once.

## Experiment

1. Split the original records by ID into training, validation and test sets before any resampling. Check coverage by year, month and recruitment site where available. Randomisation dates proxy intake. Site openings can mimic seasonal patterns.
2. Estimate the effect of an **offer** on 30-month earnings using randomized assignment. Cross-fit outcome models on training data. Check assignment probabilities against trial documentation. Evaluate using held-out doubly robust scores. Keep IDs, treatment assignments, outcomes and scores out of the actor inputs. Assume no spillovers or action-dependent arrivals.
3. Use equal-cost seats for the first experiment, enough for 25% of the annual pool. Compare identical PPO models trained on historical order, shuffled order and a mixture of historical and shuffled years. Match training effort, inputs and seeds. Add a simple budget-pacing rule and a characteristics-only policy. Repeat with the paper's variable costs as a sensitivity check.
4. Freeze each policy. On fresh paired test years preserve chronological slots and rotate the applicant sequence by a quarter of its length, wrapping at year end. Reserve this shift for testing. Also report original, reversed and shuffled order separately. No policy sees future applicants. Keep the trial score attached to its row. Stop allocating when capacity runs out.
5. Report mean incremental earnings per eligible applicant, budget use, exhaustion month and the share offered training by prior earnings group. Compare multiple training seeds. Report paired simulation intervals separately from bootstrap uncertainty over the original records, refitting models when estimating the latter.

## Main statistic

Let H be historical-order PPO and P be shuffled-training PPO. For each matched pair of years compute

    loss of calendar advantage = (H_original − P_original) − (H_shifted − P_shifted)

A positive result means the historical policy loses ground relative to the pacing control. Also report each policy's level and change. A shrinking gap alone does not show H performs worse than P. For mixed training, report protection under the shift alongside any loss in ordinary years.

This is a stress test of an allocation rule. The experiment randomized offers, not calendar changes. We cannot infer the causal effect of a recession or promise a gain from deployment. If shuffled training performs just as well, a simpler policy may suffice. Novelty remains to be checked against related work.

## First tasks

- Economics lead — verify outcomes, assignment shares and month coverage, then estimate a baseline offer effect before fitting heterogeneous effects.
- CS lead — generate paired streams, check no overspending or future information, and test that permutations preserve every annual ID and score.
- Together — freeze the test shift and metrics before viewing policy rankings.

[Dataset and setup](../jtpa/README.md) · [Earlier proposal and synthetic pilot](dynamic-policy-targeting-rl.md) · [RL walkthrough](RL-Policy-Targeting-Step-by-Step.md)


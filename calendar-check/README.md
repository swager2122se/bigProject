# Are we learning the calendar or just which sites showed up?

Before we train PPO, I wanted to check one thing. Say applicants in October have lower previous earnings than applicants in July. Did the type of person applying change at the same job centres? Or did a different set of centres start sending us data?

This matters for [our original experiment](../ideas/calendar-contribution.md). If we shuffle everyone together, we change both things at once.

## What we checked

1. **Matched the files.** All 9,223 IDs in our CSV matched the original baseline file once. The offer indicator agreed with random assignment status on every row. We used the 16 codes in `site`. The date is when someone was assigned to a group, which is our proxy for when they arrived.
2. **Counted who showed up.** Only 1988 covers all 12 months. Of its 6,090 applicants, 3,211 came from the six sites represented every month. Eight sites appear in January and 15 in October. A blank month in our sample tells us nothing definitive about local demand.
3. **Shuffled the same people two ways.** First let anyone take any slot. Then let each person swap only with someone from their own site. The second version keeps the exact number of applicants from each site in each month. Both keep the annual pool and monthly totals fixed.
4. **Checked whether the offer helped.** We used only the 3,650 training records from 1988 for the earnings comparison. We left validation and test earnings out of this analysis.

## What changed when we kept the sites fixed?

The table shows how often a shuffle made differences across months at least as large as the ones we saw. Small numbers mean the observed pattern was unusual under that shuffle.

| Before the offer | Variation explained by month | Shuffle everyone | Shuffle within site |
|---|---:|---:|---:|
| Age | 0.15% | 0.5930 | 0.6595 |
| Years of education | 0.46% | 0.0035 | 0.1945 |
| Previous earnings | 1.05% | 0.0005 | 0.0005 |

Education looked seasonal in the first comparison. Once we kept the site mix fixed, a pattern that large showed up in roughly one in five shuffles. Previous earnings still stood out, even among the six sites with records every month (1.30% of variation, within-site p = 0.0010). Month alone still explains very little of the variation across people.

**Does that mean we should save seats for a particular month?** We don't have the evidence to say that. In the training sample, people offered access earned an average of **$1,474 more over 30 months** than controls (approximate 95% interval $338 to $2,611). That's the difference for an offer, including people who never enrolled. The test for differences in the offer effect across months gave p = 0.831, or 0.846 after adjustment. We could easily miss differences with small monthly samples. A policy could still gain from pacing the budget or responding to a changing mix of applicants.

## What we do next

1. **Economics.** Fit the same simple interaction regression and a causal forest on training IDs. Start with age, education and prior earnings. Check on validation IDs whether people ranked higher actually have larger offer–control earnings gaps. Compare with giving everyone the same predicted gain. If ranking is weak, report it before interpreting PPO.
2. **CS.** Use `stream_indices` in [audit.py](audit.py). It returns a fixed vector of months and three orders of row positions. Move the applicant, cost and evaluation score together. Show the actor the slot month, available seats and pre-offer features. Keep site, original month, ID, D and outcomes hidden. Use the same draw for all policies.
3. **Together.** Freeze the policies before opening test earnings. Keep the quarter-length rotation as the original held-out test. Add the within-site shuffle as a separate check. For each order, calculate the historical PPO's earnings per applicant minus shuffled-training PPO's. Compare that gap across orders. If it falls only when we mix sites, investigate reliance on site composition. If it also falls within sites, timing within centres deserves attention.
4. **Price the protection.** For mixed training versus historical training, measure the normal-year loss C and the disrupted-year gain B in the same units. When both are positive, mixed training pays off above a disruption probability of C / (C + B). Show the two differences even if one strategy wins both cases. We can't estimate the probability of a disruption from one complete year.

No PPO results yet. The new check separates two ways of disturbing the queue. These data cannot establish that the calendar pattern repeats every year.

## Reproduce from the repo root

Use Python 3.12 in a fresh environment. The audit downloads the pinned baseline file in memory and checks its Git blob ID. To work offline, append the local path to `expbif.dta` to the second command.

```sh
python -m pip install -r calendar-check/requirements.txt
python calendar-check/audit.py
python calendar-check/test_audit.py
```

- [Site counts](site_counts.csv) · [Shuffle results](composition.csv) · [Earnings checks](earnings.txt). The script rewrites these three files. No applicant-level records are added.
- The ID split uses SHA-256 of `jtpa-v1/<recid>` modulo 10. Buckets 0–5 train, 6–7 validate, 8–9 test. In 1988 that gives 3,650 / 1,213 / 1,227. We used all 1988 baseline characteristics for the descriptive checks. Within each month we break ties randomly because our CSV has no day.
- Each feature's statistic is the share of total squared deviations explained by month means, weighted by monthly counts. We used 1,999 shuffles per comparison with seed 481. Upper tails use (1 + exceedances including ties) / 2,000. The mean of the three shares has within-site p = 0.0005. These are exploratory checks assuming exchangeability within the specified groups. Site-specific trends could also explain the patterns. Individual p-values are unadjusted for multiple comparisons.
- The training-only difference in means uses separate group variances. The joint Wald test uses OLS with an offer indicator, month indicators and their interactions. The second version adds site indicators, the three features and all their interactions with the offer. Both test 11 month interactions using HC2 standard errors assuming independent observations. These are preliminary sample comparisons. They omit site-level dependence, trial weights and any adjustment for follow-up selection.

## Why we checked this

- [Doolittle et al., study design, PDF p. 14](https://files.eric.ed.gov/fulltext/ED361489.pdf#page=14) describe changes in recruitment at some sites. [Upjohn](https://www.upjohn.org/data-tools/employment-research-data-center/national-jtpa-study) documents the trial. [Replication files](https://github.com/friedrichgeiecke/dynamic_treatment/tree/ac0fb953707398cbd07ce8cd4c1194f43211d0e8/data/input) supply the baseline fields.
- [Huang et al., JTPA application](https://naokiegami.com/paper/leverage.pdf) study generalisation across sites. Here we hold the site-by-month counts fixed when changing the order.
- [Adusumilli, Geiecke and Schilter, §5.2.1](https://arxiv.org/pdf/1904.01047#page=35) explain why timing can affect welfare. [Online resource allocation with uncertain forecasts](https://arxiv.org/abs/2402.13530) already studies robustness to prediction errors. Our proposed comparison asks how much a calendar-dependent rule relies on the changing mix of trial sites. We haven't established priority for that question.

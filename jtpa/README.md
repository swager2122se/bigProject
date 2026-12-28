# JTPA calendar dataset

Start with [jtpa_calendar.csv](jtpa_calendar.csv) and the [research question](../ideas/calendar-contribution.md). One row represents one applicant in the analysis sample. The file contains observed outcomes. A causal reward still needs to be estimated.

| Field | Meaning | Use |
|---|---|---|
| recid | Public-use study record key | Match and split only |
| D | Random assignment to access (1) or control (0) | Estimate the effect of an offer |
| earnings | Observed earnings over the 30-month follow-up in dollars | Outcome only |
| prevearn | Prior earnings from the replication table in dollars | Pre-assignment predictor |
| edu | Years of education | Pre-assignment predictor |
| age | Age in years | Pre-assignment predictor |
| year, month | Random assignment year and month | Proxy for scheduling. Use simulated month for policy decisions |

Never expose D, earnings, recid or the original date of a moved applicant to the policy. The simulator supplies current time, costs and remaining budget. Historical D is distinct from the simulated offer decision.

## Audit

9,223 unique IDs, 6,133 offers and 3,090 controls. All matched exactly once to the 20,601-row baseline. No missing fields. Age ranges from 22 to 78. Dates run from November 1987 through September 1989.

| Year | Observed months | Rows |
|---|---|---:|
| 1987 | Nov–Dec | 278 |
| 1988 | Jan–Dec | 6,090 |
| 1989 | Jan–Sep | 2,855 |

Only 1988 spans the full calendar. Repeat the comparison on 1988 alone and inspect site coverage before interpreting seasonal patterns. Do not treat unobserved months as zero demand. A historical assignment month is an imperfect measure of applicant arrival.

## Sources and reproducibility

- [National JTPA Study public-use archive, Upjohn Institute](https://www.upjohn.org/data-tools/employment-research-data-center/national-jtpa-study).
- Kitagawa and Tetenov (2018), *Who Should Be Treated? Empirical Welfare Maximization Methods for Treatment Choice*, analysis file jtpa_kt.tab.
- [Pinned replication inputs for Dynamically Optimal Treatment Allocation](https://github.com/friedrichgeiecke/dynamic_treatment/tree/ac0fb953707398cbd07ce8cd4c1194f43211d0e8/data/input). We join the analysis table to age and ra_dt from expbif.dta and retain only year and month from the date. Source terms apply. Use the public records for research and do not attempt re-identification.

From the project root with Python 3.12, run `python -m pip install pandas==2.2.3` and `python jtpa/build.py`. For offline use run `python jtpa/build.py /path/to/input` with both originals in that folder. The script checks the pinned Git object IDs, validates the merge and rewrites the CSV. The offline build was tested.

CSV SHA-256: `e441e0c874543e41ae7cb75f95ace63a4193facaf110c1fb68a2b000946a6344`.

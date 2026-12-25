# How much is a training seat worth in June?

**Dynamic policy targeting when the applicant calendar changes** · Research proposal and reproducible pilot · 25 December 2026

**Recommendation for the team** — Run a short replication and stress test before committing to a full paper. The intervention is an offer of employment services. The learner is a public agency deciding whether to use a scarce seat now or preserve it for an unknown future applicant. Start with tabular Q-learning and an exact economic benchmark. The empirical extension uses PPO and historical randomized evidence.

**Question.** If the annual pool of applicants and the budget stay identical, how much of the advantage of a time-aware RL policy survives an unexpected change in *when* different applicants arrive? Can a policy trained across several calendars protect earnings gains better than a simple rule that ignores seasonality?

This is a candidate empirical contribution. The theory of sequential allocation, the use of RL on job-training data, and robustness to arrival errors each have substantial precedents. We found a specific comparison worth running. Priority remains open.

## Why the order matters

Imagine one place left. Today's applicant stands to gain $1,000 in earnings. If the only remaining applicant will gain either $3,000 with probability 0.5 or zero, the expected value of waiting is $1,500. With probability 0.2 it is $600. The same applicant and the same estimated treatment effect justify opposite decisions. The forecast changes the **opportunity cost of capacity**.

This gives us a direct link to [the team's world-model idea](world-models-action-ranking.md). An agency can rank applicants' benefits correctly yet rank *offer versus wait* incorrectly. In our main test we freeze the benefit model and change sequence order. Annual applicant-level prediction errors are invariant to a permutation. Policy value can change substantially. This is an economic application of the prediction/decision distinction, with no need to train a visual world model.

## A small experiment we have already run

**Synthetic only.** There are 12 applicants, four seats, and three observable types with known expected gains of 1, 4 or 10 arbitrary units. The high-gain type has probability 0.5 in the first half and 0.1 in the second half. Each test stream is evaluated in its original order, reversed and randomly shuffled. Every method sees the current applicant, time and capacity. No method sees future individuals. The last row knows the reversed probability schedule.

| Online policy | Original | Reversed | Shuffled |
|---|---:|---:|---:|
| Q-learning trained on original schedule | 34.526 | 29.677 | 32.708 |
| Q-learning trained on equal mix of both schedules | 33.927 | 34.378 | 34.209 |
| Dynamic programming (DP), original schedule | 34.529 | 30.164 | 32.772 |
| DP, pooled annual type frequencies | 34.007 | 33.911 | 34.304 |
| DP, reversed schedule | 33.814 | 34.499 | 34.141 |

These are mean total gains per stream, over 20,000 paired test streams. Each Q row averages five training seeds, 120,000 episodes per seed. Across-seed standard deviations in column order were (0.003, 0.392, 0.060) and (0.023, 0.046, 0.040). They exclude evaluation sampling uncertainty. Code is at the end.

**Interpretation.** On the original schedule, ordinary Q-learning essentially recovers the DP benchmark. Reversing order costs it 4.849 units on average. Even the exact original DP loses 4.365 units. This isolates how a well-solved but misspecified timing model can fail. Training on the mixture recovers 4.701 units relative to ordinary Q under reversal at a cost of 0.599 under the original schedule. The pooled DP nearly matches mixed Q and beats it on shuffled streams. A good research result could be that this simple benchmark suffices.

The reversal is a training scenario for mixed Q. Its performance there measures protection against a known stress, not transfer to a novel regime. The shuffled order is a separate check. The mixture hides the regime, so the observation need not be Markov. Treat mixed Q as a restricted memoryless policy. We have no optimality guarantee for it. Reward separations and calendar changes are deliberately large in this demonstration. The table cannot establish the magnitude or even the direction of effects in the JTPA sample.

## Where the research gap stands

### Closest paper and code

Read [Adusumilli, Geiecke & Schilter, *Dynamically Optimal Treatment Allocation*, arXiv v5](https://arxiv.org/pdf/1904.01047v5), especially §5.2, §5.3 and Appendix C. The [author's page](https://sites.google.com/site/adusumik/research) links to [implementation files](https://github.com/friedrichgeiecke/dynamic_treatment/tree/ac0fb953707398cbd07ce8cd4c1194f43211d0e8). The repository labels its code 2026. Check for version differences before reproducing exact numbers.

- They already build a simulated annual program using JTPA participants, month-specific arrivals, variable costs and a budget. They estimate rewards from trial outcomes, train PPO, and compare stationary, time/budget-aware and static empirical welfare maximization policies. Their Swedish-style program parameters are simulation choices. The trial took place in the US.
- Their §5.2.1 attributes large gains partly to exploiting calendar patterns. They report 133% relative to classic static EWM and 116% relative to a tuned EWM in that setting. Those are model-based comparisons. They are not a measured causal improvement from rolling out RL at job centers.
- §5.2 selects the best of 50 training seeds for each policy class. Appendix C flags out-of-sample evaluation for flexible policies. §5.3 discusses effect stability and Appendix F.3 covers online learning. They also discuss known shifts in applicant distributions. The opening here is narrower than “account for changing demand.”
- Our proposed test holds the annual empirical pool fixed, changes timing without telling the deployed learner, and **subtracts the change experienced by an equally budget-aware, seasonality-blind rule**. This separates reliance on a particular calendar from the generic value of pacing expenditure. We also estimate how selection of a favorable seed affects the comparison.

### Adjacent work and what it rules out

| Prior work | What we should take from it |
|---|---|
| [Kitagawa & Tetenov, Who Should Be Treated?](https://doi.org/10.3982/ECTA13288) and [Athey & Wager, Policy Learning with Observational Data](https://doi.org/10.3982/ECTA15732) | Welfare-based treatment rules and doubly robust scores are established. Build a competitive static rule using the same information about gains. |
| [Sakaguchi, 2025](https://doi.org/10.3982/QE2288) | Dynamic treatment regimes can condition on a person's treatment history. Here different applicants are connected through one shared budget. Each gets one decision. |
| [Bandit Algorithms for Policy Learning](https://arxiv.org/abs/2409.00379) | Already uses JTPA-calibrated bandit simulations. Our agency gets no immediate earnings feedback during the allocation year. It can observe intake patterns. |
| [Externally Valid Policy Choice](https://arxiv.org/abs/2205.05561) | Population robustness already has a welfare framework. The paired experiment changes the time order while preserving the annual empirical distribution exactly. |
| [Agrawal, Wang & Ye](https://arxiv.org/abs/0911.2974), [Zhang et al., ICML 2024](https://proceedings.mlr.press/v235/zhang24ba.html) | Online allocation and nonstationary arrivals have strong algorithmic baselines. Compare against a time-varying capacity price, not just first come, first served. |
| [Best of Many in Both Worlds](https://arxiv.org/abs/2402.13530) and [Non-Stationary Online Resource Allocation](https://arxiv.org/abs/2602.18114) | Unreliable forecasts and limited historical samples are active research topics. Our narrower setting combines missing counterfactual gains, delayed outcomes and public-program intake. |
| [Budget-Constrained Causal Bandits](https://arxiv.org/abs/2604.26169) | Uplift and resource constraints already meet in online advertising. Immediate experimentation differs from the delayed public-program problem. |
| [Cheung & He, 2026](https://arxiv.org/abs/2610.19375) | Their physical planning study motivates matched training controls, paired evaluations and direct decision metrics. Its results do not establish anything about labor markets. |

**Search scope and uncertainty.** Targeted web and arXiv full-text searches covered JTPA, seasonal arrivals, dynamic treatment allocation, causal bandits, external validity, online knapsack, random and adversarial order, and forecast-aware allocation. We inspected the main empirical paper and implementation in detail. Adjacent work was screened mainly via abstracts and relevant passages. This is a focused review, not an exhaustive systematic review. Before claiming novelty, check newer author manuscripts and forward citations for the specific combination of a fixed annual pool, timing permutations, an equally paced control and independent trial-based evaluation. If another study already does this, present a reproducibility study and quantify which result depends on the selected seed, schedule or cost specification.

## Data audit and identification

The [Upjohn public archive](https://www.upjohn.org/data-tools/employment-research-data-center/national-jtpa-study) covers over 20,000 people across 16 US locations in 1987–89. The analysis subset is much smaller. Start with these [pinned input files](https://github.com/friedrichgeiecke/dynamic_treatment/tree/ac0fb953707398cbd07ce8cd4c1194f43211d0e8/data/input).

| Check | Status |
|---|---|
| Analysis table | Read `jtpa_kt.tab`. Counted 9,223 distinct IDs in 9,223 rows, 6,133 assigned an offer and 3,090 controls. Columns are `recid, D, earnings, prevearn, edu`. |
| Scale of noise | Raw mean earnings of 16,487.49 vs 15,310.52, a difference of 1,176.97 in file units. Within-arm SDs are about 17,391 and 16,392. Heterogeneity estimates and differences between similar policies may be very noisy. This is a descriptive file check. |
| Dates and age | The [environment code](https://github.com/friedrichgeiecke/dynamic_treatment/blob/ac0fb953707398cbd07ce8cd4c1194f43211d0e8/code/rctenvironments/jobtraining.py) merges `expbif.dta` on `recid` and parses `ra_dt` using YYMMDD. The file is present. Binary retrieval failed, so we have not run this merge or confirmed date coverage or site IDs. |
| Rewards | The [estimator](https://github.com/friedrichgeiecke/dynamic_treatment/blob/ac0fb953707398cbd07ce8cd4c1194f43211d0e8/code/rctenvironments/ite_estimation.py) uses leave-one-out linear regression and an empirical assignment share. The environment also has a cost subtraction and scaling. Pin all switches before comparing numbers. Never reuse full-sample fitted rewards in held-out evaluation. |

**Data gate.** Verify one-to-one keys, unmatched IDs, treatment coding, assignment odds by cohort, outcome window and missingness. Audit active recruiting sites by month and partial years. Randomization date proxies intake. Staggered enrollment or a site's study start can masquerade as seasonality. Do not infer a national business cycle from this window. If dates fail, use synthetic schedules with JTPA covariates and describe the study as semi-synthetic. If dates work but calendar patterns are weak, report that limitation. Reserve cross-site tests for adequately populated sites with verified IDs.

The trial identifies effects of **eligibility for services** under its assignment design. The main outcome is 30-month earnings. A treatment score estimates a conditional gain or provides an unbiased signal in expectation. It cannot reveal a person's two potential outcomes. The annual queue, resource costs, forced timing changes and resulting policy comparisons are modeled. Assume no displacement or spillovers, no reapplication, no feedback from offers to future intake, stable gains when moving a record in the queue, and no other change caused by date. If seasonal job prospects change the return itself, our permutation isolates an order effect only. Report this separately from any real calendar comparison.

## Experiment design

### 1. Separate prediction, allocation and evaluation

Use R for the trial analysis and Python for the environment and RL. Exchange a versioned table with pseudonymous IDs, split labels, admissible features and scores. Keep evaluation outcomes separate. No participant records in this repository.

1. Assign people to outer folds **before** scaling, nuisance fitting, estimating arrival laws or generating episodes. A starting design is five folds stratified by offer and month where cells permit. Keep a validation subset inside each training fold. Random person splits measure transfer within the historical pool. They cannot support claims about a future year. Supplement with a chronological or site holdout only if defensible.
2. In training, estimate conditional earnings in both arms using OLS, followed by regularized interactions or a forest as a sensitivity check. Use inner cross-fitting. For assignment $D$, outcome $Y$, known randomization probability $e$ and estimated conditional means $m_d$, construct

$$
G_i = m_1(X_i)-m_0(X_i) + \frac{D_i(Y_i-m_1(X_i))}{e_i} - \frac{(1-D_i)(Y_i-m_0(X_i))}{1-e_i}.
$$

Use the documented randomization scheme after checking it. Fit a smoothed training gain model $g(X)$ on out-of-fold scores. Compare training on this model with training directly on noisy scores. Give competing policies the same gain information. Neither $G_i$ nor realized earnings, assignment, personal IDs or future arrivals may enter an action decision. No immediate earnings feedback is available at deployment.
3. Freeze models and hyperparameters. Compute held-out $G_i$ using training-only fits. Play each held-out stream once per policy per ordering, indexing offline scores only **after** decisions. With exogenous arrivals and transitions determined by the chosen actions and known costs, we can reconstruct each policy's remaining budget without observing a historical sequence of budget decisions. If participation changes the state in unknown ways, this shortcut fails and the trial alone does not identify the proposed dynamic value.
4. Keep applicant-level features and the original score attached to each person during permutation. Only the policy clock changes. Never sort people on realized outcomes, assigned treatment or test-set estimated gains.

### 2. Specify the economic problem

The basic episode has a fixed number of slots $T$ and an integer capacity $B$. Start with one applicant per slot and unit resource costs. The agent observes elapsed time, remaining capacity and current pre-offer features. It chooses offer or skip. An unaffordable offer is masked. Unused capacity expires. Maximize total incremental earnings, with no discounting within a year in the main specification. This is a narrow efficiency criterion. Report access by baseline earnings group and use a prespecified distributional weighting as sensitivity analysis. Never call earnings a complete measure of welfare.

For independent arrivals under a known schedule, let $V_t(b)$ denote expected remaining earnings gains before seeing applicant $t$. With $V_{T+1}=0$ and $V_t(0)=0$,

$$
V_t(b)=E_t[\max\{V_{t+1}(b),\ g(X_t)+V_{t+1}(b-1)\}].
$$

Offer when the expected gain exceeds the value of retaining one extra seat. The difference $V_{t+1}(b)-V_{t+1}(b-1)$ is the seat's shadow price. Track it by time and capacity. A finite-pool permutation can induce dependence, so this DP is an exact benchmark under its independent training model and an approximate policy on replay. A clairvoyant ranking using future gains is an infeasible upper bound in a synthetic environment only.

Next allow a stochastic number of arrivals, heterogeneous observable costs and an unknown timing regime. Distinguish a budget cost from a social resource cost. Report gross gains under the cap first, then a net objective with justified resource costs. Keep a separate replication configuration for the original authors' specification.

### 3. Compare policies under matched information

| Policy | What it isolates |
|---|---|
| First come and feasible random selection | Basic checks on budget and reward accounting |
| Static gain threshold, tuned on validation under actual sequential exhaustion | Value of using estimated gains alone |
| Pooled DP | Time and budget pacing using a common annual distribution |
| Calendar DP | Same solver using period-specific distributions |
| Ordinary [PPO](https://arxiv.org/abs/1707.06347) and mixed-calendar PPO | Does training across timing perturbations help under matched steps, architecture, seeds and tuning budgets? |
| Optional history-aware PPO versus rolling re-estimation of DP | Can recent arrival counts and applicant composition reveal a shift without earnings feedback? |

The first RL milestone is reproducing the pilot table above with tabular Q-learning. The empirical work uses a small actor–critic network and simulator training offline. The actor outputs a probability of making an offer and the critic learns a continuation value. Begin with a logistic actor similar to the source and check a small neural version. For the simple known environment the exact solver is preferable. RL earns its place as a test of learned allocation under uncertain or partially observed intake patterns. Always include a non-neural adaptive competitor if using memory.

### 4. Freeze the tests before fitting

- **Primary empirical test.** Use the same people, number of seats and time slots in both arms. Form an original queue by assignment date with random tie-breaking. Rotate the applicant sequence by half its length, preserving the slot calendar. Hold earnings scores and costs fixed across policies within each arm. Use capacity equal to 25% of the queue rounded down. Do not train the mixed policy on this exact rotation. Reserve it for the locked test. The synthetic example above uses a different design.
- **Secondary.** Shuffle uniformly, reverse, apply smaller rotations, and swap adjacent blocks. Train the mixed policy with prespecified local shifts (for example up to one sixth of the queue). Vary capacity to 10% and 50%. Separately change the overall arrival count or benefit relationship in simulations. These change more than order.
- **Checks.** Match episode IDs, shocks and random uniforms across policies where possible. Log intake counts, action rates, fraction of high-predicted-gain applicants arriving after exhaustion, unused seats and date of exhaustion. Confirm invariance of annual feature summaries and fixed predictor error under permutation. Randomized ordering with no seasonality is a placebo. With enough seats and only positive gains, allocating to everyone must be optimal.
- **Mechanism.** Plot predicted gain minus shadow price for near-threshold decisions. Decompose the paired difference into people offered only under rule A and only under rule B. At equal utilization, these switches are the entire value difference. Use simulator-known gains to evaluate action regret only where ground truth is available.

### 5. Decide what counts as evidence

For a queue of $N$ people use held-out incremental earnings per applicant $W(\pi,s)=N^{-1}\sum_i a_i(\pi,s)G_i$ in order $s$. Report differences in original earnings units and totals per 100 applicants. Use a common denominator including those arriving after depletion. Avoid ratios when the comparison is close to zero.

**Primary contrast.** Let $L(\pi)=W(\pi,original)-W(\pi,rotated)$. Estimate $L(ordinary\ PPO)-L(pooled\ DP)$. A positive value means the learned policy loses more under the rotation than simple pacing does. This is a paired simulation contrast. It has no claim to identify the effect of moving actual application dates. Use the analogous calendar-DP versus pooled-DP contrast to isolate timing assumptions within one algorithm.

**Secondary contrast.** Compare mixed and ordinary PPO in each regime, reporting normal-calendar cost alongside protection under stress. Report the worst observed regime and mean across prespecified regimes, with no claim that those are all possible futures. Run an ablation with equal training and randomly permuted intake. Report means and dispersion over seeds, including failed runs. Compare a validation-selected seed with the typical seed on the untouched test set.

**Inference.** Separate uncertainty from trial sampling, policy training, and simulated order draws. For the pilot use five training seeds and paired evaluation streams. Before scaling, estimate the minimum detectable difference using a disjoint pilot split and a prespecified economically meaningful threshold. For final inference resample independent source units respecting trial strata and dependence, then refit the pipeline and replay paired queues. Check sensitivity to site-level dependence and leave-one-site-out results if IDs exist. With few sites and a learned nonsmooth policy, treat approximate intervals cautiously. Never use thousands of replay draws as thousands of independent trials. If the data cannot distinguish policies, publish the uncertainty and prioritize the synthetic mechanism.

## Work plan and stop rules

| When | Economics lead | RL lead | Joint deliverable |
|---|---|---|---|
| Days 1–3 | Verify coding, calendar coverage, sample flow and offer effect | Reproduce toy run, add masks and permutation tests | Confirm data feasibility and economics of the decision |
| Days 4–7 | Build held-out scores and a pooled DP | Implement a Gym-style simulator and PPO smoke test | Same streams and units, budget never exceeded |
| Week 2 | Estimate detectable differences and check calendar signal | Match PPO and DP inputs and run a training-budget comparison | Lock the protocol or trim scope |
| Weeks 3–5 | Estimate paired contrasts and access changes | Run ordinary and mixed PPO, seed and order tests | Main table, shadow-price plot and uncertainty |
| Week 6 | Write interpretation and limitations | Package configs, seeds, tests and figures | Reproducible research note |

Both collaborators should implement the first Q-learning exercise and explain the Bellman comparison. Avoid committing personal data, trained artifacts or unlicensed upstream code. The schedule is a planning estimate. We have not benchmarked full PPO training on a laptop.

**Stop or narrow** if the merge fails, calendar effects reflect recruitment only, pre-offer variables have little predictive value for gains, or sampling uncertainty overwhelms differences. Keep the synthetic benchmark as a separate result. If pooled DP dominates, explain the value of simple pacing. Do not tune until RL wins.

## Reproduce the toy pilot

Run the following standalone block with Python and NumPy (tested with NumPy 2.3.5). It requires no downloads of participant data or GPU. Training uses exploratory actions, evaluation uses greedy actions. The first number printed for each DP is its theoretical value under its own assumed independent schedule. The following three are paired test means.

```python
import numpy as np

T, B = 12, 4
gain = np.array([1., 4., 10.])
p = np.array([[.2,.3,.5]]*6 + [[.6,.3,.1]]*6)

def sample(rng, n):
    u = rng.random((n,T,1))
    return (u > p.cumsum(1)[None,:,:2]).sum(2)

def learn(seed, mix):
    rng = np.random.default_rng(seed)
    q = np.zeros((T+1,B+1,3,2))
    visits = np.zeros_like(q)
    streams = sample(rng, 120000)
    if mix:
        streams[::2] = streams[::2,::-1].copy()
    for path in streams:
        b = B
        for t,x in enumerate(path):
            if not b: break
            a = int(rng.integers(2) if rng.random()<.35 else
                    q[t,b,x,1] > q[t,b,x,0])
            nxt = q[t+1,b-a,path[t+1]].max() if b>a and t+1<T else 0.
            k = (t,b,x,a)
            visits[k] += 1
            q[k] += (a*gain[x]+nxt-q[k])/visits[k]**.65
            b -= a
    return q[...,1] > q[...,0]

def dp(probs):
    v = np.zeros((T+1,B+1))
    policy = np.zeros((T,B+1,3),bool)
    for t in reversed(range(T)):
        for b in range(1,B+1):
            take = gain + v[t+1,b-1]
            wait = v[t+1,b]
            policy[t,b] = take > wait
            v[t,b] = probs[t] @ np.maximum(take,wait)
    return policy, v[0,B]

def score(policy, paths):
    b = np.full(len(paths),B)
    y = np.zeros(len(paths))
    for t,x in enumerate(paths.T):
        a = policy[t,b,x] & (b>0)
        y += a*gain[x]
        b -= a
    return y.mean()

rng = np.random.default_rng(314)
paths = sample(rng, 20000)
cases = [paths, paths[:,::-1], rng.permuted(paths,axis=1)]
for probs in [p, np.tile(p.mean(0),(T,1)), p[::-1]]:
    policy, value = dp(probs)
    print("DP", round(value,3), [round(score(policy,x),3) for x in cases])
for mix in (False,True):
    values = np.array([[score(pol,x) for x in cases]
                       for pol in (learn(i,mix) for i in range(5))])
    print("Q mix", mix, values.mean(0).round(3), values.std(0,ddof=1).round(3))
```

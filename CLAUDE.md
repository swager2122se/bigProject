# Learning Who Benefits from Trade Wars
## Causal Machine Learning and the Generalizability of Trade Diversion

**Project collaborators:** Ashwin Singh (Economics & Mathematics, UBC) and Ajitesh Singh (Computer Science, AI option, UBC)  
**Status:** Provisional research proposal and repository guide, December 25, 2026  
**Target:** A rigorous undergraduate research paper and reproducible open-source research repository, with a possible interactive tool.  
**Estimated scope:** 12 weeks, subject to data access and identification feasibility.

> This is a starting research design, not a completed study. The research gap, variables, identification strategy and model specifications must be verified before implementation. No empirical findings are claimed.

## 1. Project overview

We want to combine empirical international economics and machine learning to understand which third-country exporters benefit from tariff shocks, and whether the underlying relationships generalize to countries or products not observed during model training.

The initial setting is the 2018–2019 US–China trade war. When the US raises tariffs on Chinese products, importers may substitute toward alternative exporters. Those exporters may respond differently depending on their pre-existing comparative advantage, production capacity, trade relationships and supply chains. Retaliatory Chinese tariffs may also change trade patterns. In addition to diversion toward the US or China, the shock can affect exports to other destinations and total exports.

A hypothetical example: a US tariff on Chinese furniture could create export opportunities for Vietnam, India and Mexico. We do not know which country benefits most, or whether the increase represents net export growth rather than diversion from other markets. This is what the data should help answer.

### Research questions

- **Primary:** Can causal ML estimate heterogeneous third-country export responses to US–China tariff shocks that generalize across previously unseen countries and product groups?
- **Secondary:** Do nonlinear causal models outperform constant-effect and conventional interaction-based econometric models when evaluated on held-out groups?
- Which pre-shock economic characteristics explain or predict the variation in estimated responses?
- How much does apparent performance deteriorate when replacing random row splits with country- or product-group holdouts?
- **Stretch goal:** Do relationships estimated from 2018–2019 transfer to a carefully defined 2025 tariff episode?

The primary scope is the historical episode and grouped validation. The 2025 extension, neural networks, graph neural networks and dashboard are optional. A credible negative result (e.g. complex models do not generalize better) is valuable.

### Motivation and learning goals

Ashwin wants practical skills in statistical learning, causal forests, orthogonalization, cross-fitting and treatment-effect evaluation beyond traditional econometrics. Ajitesh wants a technically substantial ML research problem involving data engineering, generalization, validation and potentially representation learning. Both should implement models and understand their assumptions. This is not an exercise in maximizing prediction accuracy at the expense of economics.

## 2. Literature and candidate research gap

### Essential papers (read in order)

1. **Fajgelbaum, Goldberg, Kennedy, Khandelwal & Taglioni (2024), “The US-China Trade War and Global Reallocations,” American Economic Review: Insights 6(2), 295–312.**
   - Journal: https://doi.org/10.1257/aeri.20230094
   - Working paper: https://www.nber.org/papers/w29562
   - Data and code: https://doi.org/10.3886/E194689V1
   - Economic and empirical foundation. The authors document heterogeneous third-country export responses and evidence of net export opportunities beyond reallocations across destinations. Read the published specification and appendix, rather than assuming it is a standard binary-treatment DiD. Replicate a central result before designing our extension.
2. **Fontagné, Micocci & Rungi (2024 working-paper version), “The heterogeneous impact of the EU-Canada agreement with causal machine learning.”** https://arxiv.org/abs/2407.07652
   - An existing application of causal ML to trade policy, including heterogeneous responses across product-destination pairs. Compare its estimand, identification, covariates and validation to ours; check for newer published versions.
3. **“Difference-in-Difference Causal Forests With an Application to Payroll Tax Incidence in Norway,” Journal of Applied Econometrics (2025).** https://doi.org/10.1002/jae.70001
   - A method designed for heterogeneous treatment effects under a panel DiD framework. Check its treatment timing, binary-treatment assumptions, support requirements and whether its identification can be adapted to shared product-level tariff shocks. Do not assume that the method is a drop-in replacement for the original trade paper.

### Methodological references

- Chernozhukov et al. (2018), “Double/debiased machine learning for treatment and structural parameters”: https://doi.org/10.1111/ectj.12097 — orthogonal scores, nuisance estimation, cross-fitting.
- Athey, Tibshirani & Wager (2019), “Generalized Random Forests”: https://arxiv.org/abs/1610.01271 — forest-based estimation of heterogeneous parameters.
- Nie & Wager (2021), “Quasi-oracle estimation of heterogeneous treatment effects”: https://doi.org/10.1093/biomet/asaa076 — R-learner and residualized objectives.
- GRF documentation and evaluation methods: https://grf-labs.github.io/grf/
- DoubleML: https://docs.doubleml.org/
- EconML: https://econml.azurewebsites.net/
- An Introduction to Statistical Learning (Python edition): https://www.statlearning.com/

### Candidate contribution (not a confirmed novelty claim)

Existing trade research has estimated heterogeneous export responses, and other researchers have already applied causal forests and related methods to international trade. Applying a standard causal forest to tariffs is not sufficient novelty by itself.

Our proposed contribution is a systematic comparison of the **out-of-sample generalization of heterogeneous tariff responses**, especially across exporters and product families, with an explicit separation between causal identification and prediction. We want to assess whether economic features known before the shock contain transferable information, whether model complexity helps, and how much naive validation overstates performance.

Before committing, search Google Scholar, NBER, RePEc, SSRN, arXiv and journal databases for combinations of: `trade diversion causal forest`, `tariff heterogeneous treatment effects machine learning`, `US China trade war out of sample prediction`, `trade policy causal ML external validity`, `continuous treatment difference in differences machine learning`, `cross-country treatment effect transportability`, and `trade network tariff shock prediction`. Record dates, links, designs, data, estimands, findings, validation methods and limitations in `docs/literature_matrix.md`. Check citations forward and backward from the essential papers. In particular, locate and verify any prior paper using causal forests for US imports from China. If someone has already performed the proposed comparison, refine the question or frame the work as replication/benchmarking rather than claiming novelty.

## 3. Data and feasibility

### Primary data: replication archive

The journal's replication link leads to the AEA/OpenICPSR project **194689, version V1**, distributed December 2, 2024. Its catalog states global geographic coverage and a 2014–2019 time period. Archive landing page: https://www.openicpsr.org/openicpsr/project/194689/version/V1/view . The directory is named `GTW_replication`.

**Verified:** publication, archive metadata, linked replication package, stated coverage and period.  
**Not verified:** exact file schemas, data resolution, observation counts, zero-flow representation, all download permissions, reproducibility on our machines and availability of every desired covariate. Do not invent variable names or claim data have already been downloaded.

Begin by reading the archive README and code, identifying the exact files needed for one central regression. Check licenses, access requirements, software dependencies and redistribution terms. Download only what is necessary initially.

### Supplementary sources (only as needed)

| Source | Potential use | URL |
|---|---|---|
| UN Comtrade | Bilateral product-level trade flows | https://comtradeplus.un.org/ |
| US Census International Trade API | US product-country monthly imports | https://www.census.gov/data/developers/data-sets/international-trade.html |
| USITC DataWeb | US trade and tariff data | https://dataweb.usitc.gov/ |
| USITC HTS | Tariff schedules and classification | https://hts.usitc.gov/ |
| USTR Section 301 | Official China tariff lists and modifications | https://ustr.gov/issue-areas/enforcement/section-301-investigations/tariff-actions |
| World Bank WDI | Pre-shock macroeconomic characteristics | https://databank.worldbank.org/source/world-development-indicators |
| CEPII | Gravity and bilateral trade characteristics | https://www.cepii.fr/ |

Verify specific access, vintage, concordances and coverage before integrating these sources. A public portal does not guarantee every required historical series is available for free. For China retaliatory tariffs, first use the replication files; verify against authoritative schedules if extending the sample.

### Candidate analysis unit and data dictionary

Start with the original paper's unit, then decide whether the extension should use exporter × HS product × destination × year (or month), or a collapsed exporter-product outcome over a fixed pre/post window. These are conceptual fields, **not actual dataset column names**:

| Conceptual field | Meaning |
|---|---|
| exporter | Third-country exporting economy (exclude US and China from primary bystander sample) |
| product | Harmonized System code, at verified common resolution (e.g. HS6) |
| destination | US, China, rest of world, or total world exports as appropriate |
| period | Year or month, based on actual source data |
| trade_value | Export/import value, currency and reporting basis documented |
| tariff_US_China | Policy tariff on US imports from China for that product and date |
| tariff_China_US | Retaliatory tariff on Chinese imports from US for that product and date |
| baseline_features | Predetermined exporter, product and bilateral characteristics |
| tariff_group | Product-level treatment/assignment grouping for splitting and inference |

Use HS codes as strings; preserve leading zeros. Document HS revisions, HTS-to-HS mapping, treatment aggregation weights, country codes, reporting direction, missingness versus genuine zero trade, and duplicated keys. Tariff schedules are typically at a more detailed level than HS6; never silently average rates without justifying pre-shock weights or another defensible mapping. Document exemptions, timing, baseline applied tariffs and changes in percentage points versus decimal rates.

## 4. Economic design and identification

### Define the estimand before choosing the algorithm

Let `c` denote a third-country exporter, `p` a product, `d` a destination and `t` time. Let `Y` be an appropriately defined export outcome and `X` a vector of pre-shock characteristics. A policy shock to US tariffs on China may affect third-country outcomes indirectly. It is not a tariff imposed on the third-country exporter itself.

A possible first estimand for a prespecified binary high-exposure contrast is:

$$\tau(x)=E[Y_{post}(1)-Y_{post}(0)\mid X=x],$$

or the analogous conditional effect among exposed units (CATT), if the identification and target population are for the treated. Here 1 and 0 must refer to precise tariff exposure regimes, including how other tariff shocks are handled. Under a two-period conditional parallel-trends design, the outcome difference `ΔY = Y_post - Y_pre` may be used to identify a conditional contrast between exposed and comparison products. The choice between CATE and CATT is not interchangeable; document which one the estimator targets.

For continuous tariff changes, define a dose contrast (e.g. expected change in exports from a specified tariff increment) or a clearly justified conditional slope. These are not automatically equivalent to the effect of binary exposure, nor is a partially linear DML coefficient automatically a causal dose response. Retain the continuous treatment for replication. A binary pilot can be useful for learning but changes the question and needs a substantive threshold and sensitivity analysis. Do not discretize solely to make a library run.

Primary destination candidate: US imports from third-country exporters. Also examine rest-of-world and total exports if data permit, distinguishing diversion from net export growth. Export growth is not equivalent to welfare, GDP, profit or employment gains.

### Baseline specification and design choices

1. Reproduce the published trade paper's main specification exactly (sample, outcome, tariffs, transformations, weights, fixed effects, clustering, controls). Record differences between original and reproduced estimates.
2. Develop a simple transparent extension using a constant treatment effect and predetermined interactions. If a two-period design is defensible, an illustrative working model is:

   $$\Delta Y_{cp}=a_c+b_{g(p)}+\beta T_p+\gamma'X_{cp}+T_p\delta'X_{cp}+u_{cp},$$

   where `T_p` is a defined exposure contrast and `g(p)` a broader industry grouping. This is a schematic, not the published model or a finalized identification strategy. Include other tariff shocks where necessary, verify within-group variation and choose appropriate fixed effects. Exact HS-product fixed effects absorb a treatment that varies only at that product level in a collapsed cross-section; product × time fixed effects likewise absorb a common product-time shock in a panel.
3. If using multiple periods or staggered tariff rounds, avoid treating conventional TWFE as automatically valid under heterogeneous timing and effects. Use a design consistent with the original variation, or appropriate cohort/time-specific contrasts with eligible comparison groups.
4. Define the outcome transformation before estimating: log changes for positive flows (with selection limitations), levels or other justified alternatives for zeros. Consider PPML for suitable trade-flow benchmarks; PPML and log specifications have different estimands. Do not add an arbitrary constant and interpret every coefficient as an elasticity.

### Threats and required diagnostics

- **Endogenous policy selection:** tariffed products may differ in pre-trends, demand, politics, supply constraints and strategic importance. DML and causal forests do not resolve unmeasured confounding.
- **Parallel trends/anticipation:** test pre-shock dynamics where possible; define the pre-period before relevant announcements, not merely before implementation. Passing a pre-trend test is not proof of identification.
- **Shared assignment:** all exporters of a product may face the same China tariff shock; thousands of rows are not thousands of independent tariff assignments. Estimate effective group counts; choose inference and cross-fitting at appropriate assignment/dependence levels (potentially product or broader tariff-list groups, with exporter dependence considered). Use multiway clustering or cluster resampling when justified; few clusters require special care.
- **Spillovers/interference:** trade is a network. Untariffed comparison products may also respond through substitution, input prices or general equilibrium. Define an exposure mapping and the policy contrast it represents. State what interference restrictions are necessary, and interpret estimates as relative/reduced-form exposure responses if a no-spillover causal effect cannot be defended.
- **Concurrent shocks:** Chinese retaliation, third-country tariffs, currency movements, sector demand, other policy changes. Avoid conditioning on variables caused by the treatment.
- **Overlap:** inspect propensity or dose distributions, effective sample size and covariate balance. Declare trimming and target population; do not extrapolate unsupported effects.
- **Measurement and composition:** tariff mapping, zero trade, entry/exit, re-exports/transshipment, unit values vs quantities, nominal vs real values, sample selection, weighting.
- **Transportability:** generalization requires adequate feature and treatment support and stability of relevant causal relationships. Geographic holdouts alone cannot establish transfer to a different trade war.

If a defensible identification design is not available, present results as predictive/associational evidence, revise the research question, or restrict the causal analysis to the original paper's identified estimands. Never describe SHAP values or feature importance as causal effects of the features themselves.

## 5. Pre-shock features and models

Candidate features, subject to source availability:

- Revealed comparative advantage (Balassa RCA), calculated from pre-shock trade totals.
- Initial export values, destination shares, growth trends and product specialization.
- Initial US import market share and reliance on China as a source of inputs (if measurable).
- Market concentration (HHI), export diversification and number of trading partners.
- Pre-shock GDP per capita, GDP, geography, distance and trade-agreement indicators.
- Product characteristics or industry categories; upstream/downstream exposure if justified.

Use features known before treatment. For a genuinely ex ante forecast, use only policy information available in the forecast scenario and data vintages available at the forecast date. A post-shock outcome can be used as a training label, not as a pre-shock feature. Build a feature provenance table with timing and source. Keep the first pilot to a small set of reliable variables; a massive feature list is not the objective.

### Required benchmark sequence

| Order | Model | Purpose |
|---|---|---|
| 1 | Published econometric model | Establish a reproducible reference |
| 2 | Constant-effect and prespecified interaction models | Transparent heterogeneity benchmarks |
| 3 | Ridge/LASSO/Elastic Net interactions | Learn regularization; reduce overfit |
| 4 | R-learner or an appropriate orthogonalized learner | Estimate heterogeneity through residualization, using a justified identifying design |
| 5 | Causal forest / DiD causal forest where appropriate | Flexible nonlinear heterogeneity |

For a partial-linear binary-treatment illustration, let `m(X)=E[ΔY|X]` and `e(X)=E[T|X]`. The R-learner minimizes the residualized loss:

$$\sum_i \left[(\Delta Y_i-\hat m(X_i))-(T_i-\hat e(X_i))\tau(X_i)\right]^2.$$

Use out-of-fold nuisance estimates and group-aware cross-fitting. This loss does not create causal identification; justify the outcome differencing, treatment contrast and nuisance specification first. Cross-fitting is distinct from the final external validation split. DML is an estimation framework, not a single predictive algorithm and not a guarantee of heterogeneous effects. Prefer established implementations or test a custom implementation on simulated data with known effects.

### Optional ML extensions (only after core models work)

- Neural R-learner or another justified architecture for nonlinear effect heterogeneity, using PyTorch.
- Domain adaptation or representation learning for new exporters or product families, evaluated with strictly inductive held-out tests.
- Graph-based features or a graph neural network: nodes may be countries (or country-product nodes) and weighted directed edges may represent pre-shock trade flows. Start with simple network statistics; evaluate incremental value before adding a GNN. Graph construction must not use post-treatment information or leak held-out outcomes via message passing.
- Cross-episode evaluation on 2025 tariffs: separately reconstruct treatment regimes, direct tariffs on third countries, retaliation, event timing, exemptions, tariff revisions, HS harmonization and comparable outcome windows. A new episode is not automatically the same treatment or target population. Report domain shift and uncertainty.

## 6. Validation: the central empirical contribution

Random row splitting can make a model look successful because closely related rows, exporters, products and shocks appear in both training and test data. Ajitesh's accent-classification experience with speaker leakage is a useful analogy. For this project, the analogous failure is learning country/product identifiers or common shock patterns instead of transferable relationships.

### Split protocol

- **Primary:** held-out product families (e.g. HS2 or HS4, selected after auditing counts). All periods, destinations and exporters for a held-out product family stay together. This tests transfer to new product shocks.
- **Secondary:** held-out exporters, with all their records held out. This tests transfer to new exporters under largely shared shocks; it is not independent validation of new product shocks.
- **Optional stress test:** hold out both exporter groups and product families if sample size and overlap are adequate. Exclude records that bridge the train/test boundaries as needed.
- **Diagnostic only:** compare against ordinary random row splits, labeled explicitly as potentially optimistic. Never use them as the primary evidence.
- Use nested grouped CV within outer training data to tune models; do not tune using outer test outcomes. Preserve a split manifest, seeds and grouping rationale. Fit scaling, imputation, feature selection, nuisance models and any target encoding only in the appropriate training folds. Fixed-effect models cannot estimate a new exporter effect using test outcomes; use a prespecified treatment-effect scoring protocol that works for unseen groups.

### Evaluation: causal effects are not observed labels

No observation simultaneously reveals exports under both tariff regimes. Consequently, RMSE against observed export growth is an outcome prediction metric, not proof of CATE accuracy. Similarly, treating estimated in-sample effects from another model as ground truth is invalid.

Use a layered evaluation:

1. **Synthetic tests:** simulate realistic grouped data with known treatment effects, confounding and nonlinear heterogeneity. Test estimation recovery (e.g. PEHE/RMSE against true simulated effects), uncertainty and leakage handling. Simulations are clearly labeled, never mixed into real results.
2. **Observed outcome prediction:** report RMSE/MAE or appropriate metrics only as a separate predictive benchmark.
3. **Held-out causal evaluation:** generate predictions using training groups; form prespecified bins or ranks of predicted effects in held-out groups. Estimate group-level effects using the original identifying design or a justified cross-fitted orthogonal score, with valid uncertainty. Assess calibration, high-minus-low effect contrasts and ranking ability. If compatible with the binary/continuous estimand and group dependence, compare held-out R-loss, best linear projection, or RATE/TOC-style evaluation. Never construct a binary AIPW score for a continuous treatment without adaptation. Any target-sample nuisance fitting must be a separately specified cross-fitted evaluation procedure, not a way to update the tested model.
4. **Uncertainty:** report fold-level estimates, cluster-aware intervals and effective assignment groups. Separate exploratory heterogeneity from confirmatory hypotheses and address multiple comparisons. Test robustness to treatment definitions, outcome transformations, weights, exclusion rules, and reasonable clustering alternatives.

Predefine weighting: an equal exporter-product average and a pre-shock trade-weighted average answer different economic questions. Report both where appropriate. Report results even when effects are weak or causal ML underperforms.

## 7. Collaborators and responsibilities

| Workstream | Ashwin | Ajitesh |
|---|---|---|
| Trade economics, literature, causal identification | Lead | Review |
| ML literature and model theory | Joint | Joint |
| Archive audit, harmonization and ingestion | Joint | Lead |
| Replication and econometric baselines | Lead | Review |
| Causal ML implementation and experiments | Joint | Joint |
| Grouped validation and leakage tests | Joint | Joint |
| Neural/network methods, if justified | Support | Lead |
| Inference, robustness and interpretation | Lead | Joint |
| Writing and reproducibility | Joint | Joint |
| Optional interactive research tool | Support | Lead |

**Ashwin's relevant background:** Economics and Mathematics, advanced econometrics (DiD, event studies, IV, RDD), panel data, international/public economics, Stata, R and Python; previous OECD migration/housing panel research. Wants to learn rather than delegate the ML.

**Ajitesh's relevant background:** CS with AI option; Python, PyTorch, applied ML, optimization, databases, software engineering; experience training a custom CNN, implementing a decoder-only transformer, detecting speaker-level leakage, building data pipelines and deploying models. These are strengths for engineering and validation, not evidence of prior causal inference expertise.

Both collaborators should be able to explain each model, its assumptions, the evaluation procedure and findings. Rotate code review and write short experiment notes. Avoid unnecessary division into an economics person who never codes ML and a CS person who never engages with identification.

## 8. Implementation and repository conventions

Suggested stack: Python (pandas or Polars, NumPy, scikit-learn, statsmodels/linearmodels, EconML/DoubleML where appropriate, matplotlib), R (`fixest`, `grf`) and Stata if needed for faithful replication. PyTorch is optional for the later neural extension. Choose the simplest workable stack; pin actual package versions after testing. Use CPU-friendly prototypes before scaling. No paid APIs or cloud GPUs assumed.

Proposed repository structure (create incrementally, not all at once):

```text
trade-diversion-ml/
├── CLAUDE.md                  # This file (uppercase recommended for Claude Code)
├── README.md
├── .gitignore
├── pyproject.toml              # or one agreed dependency/lock-file approach
├── configs/                    # samples, variables, splits, experiment settings
├── data/
│   ├── raw/                    # immutable, local; ignored by Git
│   ├── interim/                # ignored by Git
│   └── processed/              # ignored by Git unless redistribution allowed
├── docs/
│   ├── literature_matrix.md
│   ├── data_dictionary.md
│   ├── identification.md
│   ├── analysis_plan.md
│   └── decisions.md
├── replication/                # instructions and original-paper reproduction code
├── src/
│   ├── data/                   # ingest, validate, harmonize
│   ├── features/               # predetermined features
│   ├── models/                 # baseline and causal estimators
│   ├── evaluation/             # grouped splits, scores, inference
│   └── visualization/
├── tests/                      # data, splits, synthetic effect recovery
├── notebooks/                  # exploration; core logic belongs in src/
├── results/                    # small reproducible tables, plots, metadata
└── paper/                      # draft, bibliography, generated figures
```

- Store source URLs, access dates, file checksums, licenses, original scripts and provenance. Keep raw files immutable. Do not commit restricted data, tokens or credentials. Check licenses before redistributing code or data.
- Separate research code from exploratory notebooks. Use relative paths, deterministic seeds and configuration files. Record data hashes, split IDs, library versions, run commands and Git commits with every experiment.
- Test uniqueness of panel keys, tariff mappings, missing/zero handling, aggregation consistency, pre-treatment feature timestamps, group disjointness and synthetic effect recovery.
- Use branches and pull requests; review data, identification and ML changes together. Do not overwrite original replication files. Keep a changelog of departures from the published design.
- Make all paper tables and plots reproducible from documented commands. Include data access instructions, limitations and actual AI assistance disclosure where appropriate.

## 9. Timeline and completion gates

| Week | Goal | Deliverable |
|---|---|---|
| 1 | Literature and data feasibility | Literature matrix, archive inventory, feasibility memo |
| 2 | Research design and ML foundations | Data dictionary, estimand, identification memo and frozen provisional split plan |
| 3–4 | Replication | Reproduced central regression, documented discrepancies and clean analysis sample |
| 5–6 | Baselines and causal ML | Linear/regularized benchmarks, synthetic tests, first orthogonalized/forest model |
| 7–8 | Grouped validation | Held-out country/product evaluations, calibration and comparison tables |
| 9–10 | Robustness and inference | Sensitivity analyses, uncertainty, optional extension feasibility check |
| 11–12 | Paper and repository | Reproducible results, research draft, documented code and limitations |

### Mandatory go/no-go checkpoints

- **End of week 1:** Do we have usable data and enough independent tariff-assignment groups? Is the proposed gap distinct from the closest existing work? If not, narrow or pivot.
- **End of week 4:** Can we reproduce the baseline and defend the target estimand? If not, investigate or scope the project as replication/prediction, not causal discovery.
- **End of week 8:** Are causal scores and overlap adequate to compare models fairly? If not, report the failure and limitations rather than manufacture performance.
- Only begin optional deep learning, 2025 extension or dashboard if the core benchmark is credible. Do not make any of those a graduation requirement for the project.

## 10. Intended deliverables

1. An academic-style paper: introduction, literature, economic mechanism, data, identification, methodology, results, robustness, limitations and conclusion.
2. A reproducible replication and benchmarking repository with clean scripts, tests, data-access guidance and experiment records.
3. Results comparing simple econometric and causal ML methods under group-aware validation, with uncertainty and support diagnostics.
4. Optional small interactive explorer showing *estimated* historical export responses and uncertainty (not a guaranteed trade forecast or policy recommendation).
5. A possible undergraduate research presentation or working paper, only if the results warrant it. Publication is not promised.

## 11. Instructions for Claude / coding assistants

Act as a research collaborator and tutor in economics, causal inference, statistical learning and software engineering. Prioritize correctness, reproducibility and learning over complexity. This file is provisional guidance; explicit collaborator decisions in `docs/decisions.md` supersede it.

- Before writing substantive code, read this file, inspect the repository, and identify the current milestone. For the first session, propose an archive audit and literature matrix rather than implementing a full pipeline.
- Never fabricate citations, data schemas, sample sizes, estimates, significance levels, test results or claims of novelty. Distinguish verified source content, assumptions, proposed methods and actual results. Cite primary papers and source links in research notes.
- Keep the difference between prediction and causal inference explicit. Explain the identifying assumptions and estimand before selecting an estimator. Flag incompatible binary/continuous treatment choices, endogenous policy selection, shared tariff assignment, interference and extrapolation.
- Explain mathematical ideas at a level suitable for an economics/math undergraduate and a CS/AI undergraduate. Show notation, intuition and code in manageable increments. Do not hide critical methodological choices behind libraries.
- Treat grouped validation and prevention of leakage as first-class requirements. Do not read held-out outcomes to choose models, use post-treatment features, or perform global preprocessing before splitting. Write tests that enforce this.
- Start with simple reproducible benchmarks; recommend advanced models only when there is a substantive reason and a feasible evaluation. Do not confuse model sophistication with research quality.
- Use simulation when testing effect recovery; label synthetic outputs clearly. Never present simulated results as empirical evidence.
- Inspect actual files and official package documentation before inventing commands or interfaces. Make small reviewed changes; run relevant tests and report what was and was not executed. Do not silently change treatment definitions, sample selection or identification assumptions.
- Ask collaborators to resolve consequential research decisions, and record alternatives, rationales and outstanding issues. Protect credentials and honor data licenses. Do not push, publish or redistribute materials without permission.
- At the end of each work session, summarize completed work, evidence, open questions and the next concrete task. Keep research notes and decisions current.

## 12. First joint session checklist

- [ ] Agree on the provisional title, primary question and manageable historical scope.
- [ ] Both read the abstract, introduction and empirical strategy of Fajgelbaum et al. (2024).
- [ ] Review the trade paper's appendix and replication README; list files, software requirements and download constraints.
- [ ] Inventory the actual treatment variables, outcomes, dates, product resolution and country identifiers; count independent treatment groups.
- [ ] Read the EU–Canada causal ML paper and DiD causal forest paper; compare them to our proposed design.
- [ ] Build the literature matrix and check whether the generalization gap already exists in prior work.
- [ ] Decide on a provisional estimand and comparison group; document interference, pre-trends, overlap and exposure mapping concerns.
- [ ] Identify one published result to reproduce and write acceptance criteria for replication (sample size, coefficient, standard error and tolerance justified by software differences).
- [ ] Set up a private shared Git repository and commit the agreed project brief. Rename to `CLAUDE.md` for conventional Claude Code discovery.
- [ ] Only after the feasibility gate, freeze a first analysis plan and begin implementation.

**Immediate objective:** a credible feasibility memo and a replicable baseline, not an elaborate ML architecture.

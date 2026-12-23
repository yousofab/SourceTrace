# SourceTrace 03 • Which changes in source judgments can we identify?

23 December 2026 | Methods and validation | [فارسی](REPORT.fa.md)

The inference we can defend is a change in standardized discrimination or response criterion under specified conditions. A change in the absolute strength of an encoded memory requires additional assumptions. This distinction changes what the study should measure.

## Evidence update and provenance

The focused search revisited the project name and evaluation repository, AI attribution at delay, unequal-variance SDT, source ROC selection, hierarchical estimation and model recovery. Both the [CHI article](https://doi.org/10.1145/3772318.3791494) and [OSF entry](https://osf.io/dvkj9/) point to the existing access issue. The Bayreuth evaluation endpoint could not be retrieved and an exact-name GitHub search returned no mirror. The CHI trial records, code and reuse terms remain unverified. Phase 2's printed-table reconstruction remains descriptive. None of the following synthetic effect sizes were estimated from the CHI sample.

| Evidence | Decision |
|---|---|
| [Slotnick & Dodson, Table 1](https://doi.org/10.3758/BF03195305) | Reanalyze all recognition thresholds, retaining source ratings for rejected targets. |
| [Schütz & Bröder, 2011](https://pubmed.ncbi.nlm.nih.gov/21310688/) | A rating ROC alone cannot adjudicate continuous and threshold mechanisms. |
| [Wilson & Collins, 2019](https://doi.org/10.7554/eLife.49547) | Check parameter error and full model confusion separately. |
| [Correcting for unequal variance using response time, 2026](https://doi.org/10.1016/j.isci.2026.114998) | Test scale sensitivity. Response time is a prospective auxiliary measure. Transfer from perceptual detection to writing is unverified. |
| [Individual recovery in M³, 2026](https://doi.org/10.1016/j.jmp.2026.103015) | Keep person-level prediction outside the scope of population parameter recovery. |
| [Optimal design for identifiability and discrimination, 2026](https://doi.org/10.1016/j.mbs.2026.109710) | Distinguish choosing a model from estimating its parameters. This is a methodological analogy from another field. |

## Full aggregate benchmark

[ratings.csv](ratings.csv) contains the numeric frequencies from Table 1 of Slotnick & Dodson (2005), reanalyzing Yonelinas (1999), Experiment 2. Twenty-four participants rated 80 words from each voice and 80 novel words. M/F refer to voices. Old confidence runs from 6 to 1, source ratings from 1 to 6. All 18 row and 18 column totals agree. These are aggregate counts, without participant identifiers. This is a direct arithmetic check of a known selection phenomenon. It provides no estimate of an AI writing effect.

In [gates.csv](gates.csv), source ratings 4–6 predict M. AUC is the probability that a random M item receives a higher source rating than a random F item, counting ties by half. Tightening the minimum old rating from 1 to 6 changes conditional accuracy from 2384/3840 to 1262/1660, while the joint success rate drops to 1262/3840. No responses were changed. Accepting every item as old admits all 1,920 foils. Report false recognition separately. No independent-trial confidence intervals were computed.

## What the simulation tests

For a target, code the binary response as whether the reported ideation assistance matches actual elaboration assistance. Compute this offline. Never reveal the elaboration label. T is +½ when actual stage labels agree and −½ otherwise. Display compares final wording with original keywords. The estimand averages over directions of assistance and cannot isolate a generic preference for saying AI. Retain the unfurled AH and HA strata in a real experiment.

The three incentive levels I = −1, 0, 1 are mathematical shifts toward reporting the same or different assistance. In a participant implementation, use opposite AI versus noAI reporting payoffs, balanced independently of ground truth, then reverse the sign for noAI elaboration. Do not assign payoff using a hidden answer. This equivalence requires balanced cells and symmetric response effects.

### Screen

[recovery.py](recovery.py) simulates 400 panels per configuration. Display X is centered at ±½. The evidence mean is T(1.15 + writer slope + X Δd) + .25 − writer intercept − X Δc + .5 I. Independent Gaussian slope and intercept SDs are .3 and .4. Residual variance is 1 − .4² − .15² to normalize marginal evidence. The two effects are 0 or −.50 for discrimination and 0 or −.25 for criterion. All values are illustrative. Each writer has 2 or 4 opportunities per cell. Selection removes opportunities before scoring only in its designated stress case.

Training uses extreme blocks only, a half-count correction and their mean on the probit scale. Neutral predictions impose neither, one or both display contrasts. Held-out binomial log scores use the same writers, with no new-person generalization claim. Pick the simplest model within two natural log units of the best and break complexity ties by score. The margin is arbitrary. [recovery.csv](recovery.csv) includes results with no tolerance, four prediction counts per row, bias and RMSE of unrestricted contrasts. Each 400-panel proportion has Monte Carlo SE at most 2.5 points. Paired random streams support scenario comparisons. The weak-incentive benchmark can still predict the midpoint by averaging, which does not establish a scale anchor.

Stress cases change residual SD by a factor 1.45, change the incentive slope from .5 to .1 in both displays, add a nonlinear neutral offset, or select via correlated recognition evidence. A scale-only generator labeled null has zero **unstandardized** shifts. Its standardized discrimination really changes. The apparent false selection rate is relative to the raw-mechanism interpretation.

### Identifiability check

For display j and writer i let

    P(match) = Φ((T d_j − c_j + b_j I − a_j u_i) / σ_j),    u_i ~ N(0,1).

Multiplying all five display-specific coefficients, including σ, by any positive constant leaves every probability unchanged, even conditional on the writer. Thus a third incentive level alone cannot establish equal evidence units. Phase 2's out-of-sample idea is useful for falsifying a restricted model. It cannot remove this invariance on its own.

[scale.py](scale.py) tests the assumption of common incentive response using the ratio of the two probit slopes. Retain both slopes above .15 and ratios strictly between .5 and 2. These illustrative filters can select favorable panels. At 96 × 48 with zero raw shifts, the correction reduces Δd RMSE from .331 to .173 under a residual-scale change. When only response to incentives changes, it increases RMSE from .098 to .549 on 399 usable panels. Only 2/400 weak-anchor null panels pass. Do not use this correction routinely.

## Hierarchical recovery

[hierarchy.py](hierarchy.py) uses a Gaussian writer intercept integrated by Gauss–Hermite quadrature. Conditional responses are binomial. Independent normal priors for baseline d, baseline c, Δd, Δc, common incentive, log ratio and log baseline writer SD have means (1,0,0,0,.4,0,log .4) and SDs (.8,.7,.6,.5,.4,.4,.6). An optional incentive interaction has prior N(0,.4²). Estimate the posterior mode by BFGS with analytic gradients and approximate uncertainty using the inverse local Hessian. This is approximate Bayesian inference. No MCMC or full prior-predictive calibration was performed.

Three fits use display 0 as reference and display 1 as final wording. Both raw models hold the writer loading constant and estimate residual scale ratio. Fixed constrains incentive response across displays. Flex allows an interaction. Standard fixes residual SD to one within each display, estimates the writer loading ratio and allows an incentive interaction. Standard targets d1/σ1 − d0/σ0. Its criterion contrast uses the same standardization. In the scale stress, its correct Δd target is about −.357 while the raw target is zero. Comparing RMSE across these different targets as a ranking would be misleading.

The hierarchy experiment is separate from the screen. It has a random intercept only, reference d=1.15, c=−.25, incentive=.5, writer SD=.4 and unit reference residual SD. Each generator uses 100 synthetic panels, 96 writers and four responses per cell. Scenarios vary one assumption at a time. Both changes d and c by −.50 and −.25. Scale multiplies residual SD by 1.45. Incentive lowers the display 1 slope to .35. Writer multiplies the display 1 writer loading by .55. Prompt adds 12 shared N(0,.45²) family slopes on display 1 discrimination. The prompt target is the generating population coefficient. The fitted hierarchy omits these slopes. Seeds 801 to 900 are shared across fits. Coverage is the fraction of mode ±1.96 approximate SD intervals including the fixed truth. Monte Carlo SE is at most five points per cell. [validation.csv](validation.csv) contains all 1,800 fits summarized across 600 panels. The four single-panel diagnostics in [hierarchy.csv](hierarchy.csv) give maximum absolute mode changes .000014 for 31 versus 61 quadrature nodes and .01765 or less for doubling the log-scale prior SD.

The standard fit protected against changes in response to incentives and changes in writer loading in these tests. Its sensitivity contrast covered in only 75 of 100 panels with shared prompt effects. All three models still impose a single writer factor, the same writer ranking across displays and a probit link. No causal mechanism follows from coverage.

## Design repair at constant workload

[prompts.py](prompts.py) changes the endpoint to an observable interaction. Take the difference between match-report probabilities for true agreement and disagreement, then subtract that difference under keywords from its counterpart under final wording. Use neutral incentives and balanced assignment. In a separate null benchmark, use latent mean (truth−.5) × (1.15 + (display−.5) × family slope) + .25 − writer effect, slopes N(0,.45²), writer effects N(0,.4²), standard normal noise. Symmetric coding gives a population interaction of zero.

Use 96 writers × 48 targets in every panel. Rotate four conditions within writer groups over 12, 24, 48 or 96 prompt families. Compare writer-only variance with the writer plus family minus intersection estimator of [Cameron, Gelbach & Miller](https://doi.org/10.1198/jbes.2010.07136), applied to cell-centered influence sums with group-count corrections. Use t quantiles with the smaller cluster count minus one degree of freedom. This convention is a simulation choice. Log nonpositive estimates and set their width to zero. None occurred. Each design has 1,000 panels. The Monte Carlo SE around .95 is about .007. Coverage is for one null generator. It is not power or validation of the hierarchical fit.

| Families | Writer-only coverage | Crossed coverage | Sampling SD in percentage points |
|---:|---:|---:|---:|
| 12 | 70.8% | 94.2% | 4.97 |
| 24 | 79.5% | 95.3% | 3.90 |
| 48 | 87.6% | 94.4% | 3.24 |
| 96 | 91.2% | 94.6% | 2.96 |

Moving from 12 to 96 reduces sampling SD about 40% here. Developing more prompt families has an authoring cost. Compare 48 and 96 in the next pilot. Wider intervals reflect uncertainty previously missed. The generated allocation.csv is a deterministic 4,608-row template for 96 families. Randomize writer slots, family IDs and trial order before real use. Add direction, foils, incentive blocks and counterbalancing before recruitment. The template is for the neutral contrast only.

## Decision and replication

Keep an observable probability interaction as primary and standardized hierarchical contrasts as secondary. Record recognition before display randomization. Where consent and burden permit, obtain forced source judgments even on misses, mark those responses as guesses or uncertain separately, and include matched foils. Report recognition, both source reports, joint success over all targets and time cost separately. Retain the directional AH→HH outcome as a secondary hypothesis. Test new writers and prompt families before deployment. Model the paired elaboration response and recognition jointly in a later extension. This phase simulates one source judgment with a recognition-selection stress. No CHI model refit, human recruitment or release of participant data occurred.

From the repository root with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0 run:

```sh
sh p3/run.sh
git diff --exit-code -- p3
```

All inputs to this phase are in the repository. No download is needed. The generated allocation is ignored by Git. Last digits may vary across numerical libraries. Seeds and estimators are in the scripts. The design grid and tolerance are exploratory. Hold a fresh simulation set for confirmatory design selection.

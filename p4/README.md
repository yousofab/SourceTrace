# SourceTrace 04 | What can an author report after a recognition miss?

23 December 2026 · [گزارش فارسی](REPORT.fa.md) · [Evidence and protocol](protocol.md)

## Decision

Collect both source judgments after the common recognition question on all pilot targets, including misses, if acceptable to participants. Mark guessing and permit refusal. The full design measures reports under questioning. It cannot determine the mental origin of a thought. If burden is high, randomize follow-up among misses and record the draw probability. A quarter-sample loses too much precision for the small shift tested here.

Preserve the Phase 3 discrimination contrast. Add the tendency to report the idea as matching the actual elaboration condition as a distinct outcome. Lock the confirmatory outcome before any human data. They answer different questions.

## Reproduction

From the repository root with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0 run `sh p4/run.sh` then `git diff --exit-code -- p4`. No browser, downloaded participant data or network is required. All count inputs are included. Program outputs use rates on the 0–1 scale. A question count denotes a paired source probe per target. The two questions themselves, recognition, foils, timing and dropout add costs.

| Module | Output | Unit |
|---|---|---|
| external.py | external_results.csv, audit.csv | Published frequencies and synthetic resampling of fixed counts |
| panels.py | design.csv | 3 designs × 2 shifts × 400 panels, matched draw policies |
| predict.py | prediction.csv | 32 seeds per coupling, identical splits across models |
| efficiency.py | efficiency.csv | 500 panels per shift, common trials across offsets |
| holdout.py | holdout.csv | 8 designs × 2 shifts × 500 panels on a separate seed range |
| auxiliary.py | auxiliary.csv | 40 paired tests with identical response labels |

The comparisons reuse random streams across scenarios for paired evaluation. Results are exploratory. The design grid was extended after inspection. It has no untouched confirmatory split.

## Human data checks

In [Schaper et al., Table 1](https://doi.org/10.3758/s13421-025-01757-2), two experiments contributed 23,136 responses from 241 people. external.csv records each source and response cell. C denotes control, X belief manipulation, E expected, U unexpected, N new. Each of three trial types sums to 32 per person. In Experiment 2, conditional accuracy changes from 74.71% to 73.62%, whereas recognition AND correct source changes from 56.02% to 56.69% and foil endorsement from 12.55% to 16.96%. Different denominators reverse the direction of the descriptive comparison. These estimates have different meanings. There is no person-level significance test here.

Bounds for all-target forced accuracy assume the recognized answers would remain unchanged. Set every miss to wrong or right. In Experiment 2 the bounds are 56.02–81.04% and 56.69–79.69%. The source responses on misses were unavailable. Do not recover them by joining other studies.

[Slotnick & Dodson, Table 1](https://doi.org/10.3758/BF03195305) includes ratings even after low recognition. We retain all 3,840 studied words from p3/ratings.csv and simulate sampling k of the n rejected targets without replacement, estimating correct rejected responses by n times the sample mean. At old rating ≥4, 2,618 were accepted. Conditional accuracy 68.45% differs from full 62.08%. Sampling 306 of 1,222 rejected responses gives 2,924 total paired opportunities in the analogous design, with an exact conditional SD of 0.787 percentage points. The actual table contains a single source judgment per item. The 10,000 resamples per positive fraction target this fixed table, without writer clustering, workload, or behavior changes. Zero sampling reports conditional accuracy alone.

## Joint model and identifiability

For each studied item define R = old response, I = correct idea source, E = correct elaboration source. These are binary and observed correctness requires both recorded truths. We estimate all eight probabilities through

    P(R,I,E | z) = P(R | z) P(I | R,z) P(E | I,R,z).

This is a factorization. It does not show that one answer caused another. Each logit has eight display × workflow intercepts and centered order. Crossed variants include writer and prompt intercepts with Gaussian penalties (SD .5, other coefficients SD 2). The recognized-only study identifies four recognized cells and one collapsed miss cell. The three remaining degrees of freedom within the miss distribution are unidentified. Observing a positive random fraction among misses, with complete responses and no effects of probing, restores design-based access to those cells. No observation on misses means no such inference.

Prediction uses penalized modes and zero offsets for unseen levels. The fixed baseline retains chaining but omits IDs. Independent removes the I term from E while keeping R and crossed intercepts. Predictions enumerate all paths before seeing test outcomes. One quarter of writers and families are held out independently. Training uses the intersection of retained groups. Each test stratum is disjoint from training trials. Training uses all R labels and sampled source labels. All synthetic test labels are used for scoring. Assignment and true workflow are known at prediction time. No raw text, participant traits, confidence, or time are needed.

At coupling +.9 and 25% follow-up, joint negative log score (lower is better) is 1.686 vs 1.709 for new writers and 1.693 vs 1.720 for new families, crossed chain versus fixed. For both unseen it is 1.705 vs 1.701. Prefer the fixed baseline for that setting pending independent testing. The crossed chain gain over conditional independence for both unseen falls from .01861 to .00019 nats at zero coupling. No useful universal superiority follows. The generator itself favors a chain, and common effects can induce residual association even at zero direct coupling.

## Simulation specification

Writers each see 24 or 48 distinct families. A cyclic allocation balances all eight display × actual assistance cells within writer and family. Randomly permute cells per eight-writer block and order within writer. The retrieval display X is concealed until recognition. Common evidence C = writer − family − .8 × centered order with independent normal SDs .65 and .62. Let A and B be actual assistance at ideation and elaboration, S = +1 for agreement and −1 for disagreement. Simulate Bernoulli responses with these logits.

    R   1.05 + C − .25 A − .15 B
    I   −.45 + 1.6 R + .58 C + .23 S + (X−.5)(effect S + family slope + writer slope)
    E   −.38 + 1.62 R + .53 C + coupling (I−.5)

Slope SDs are .38 and .32. A zero shift has random, mean-zero display slopes. It is a population null, not a sharp null on every item. The base coupling is .9. Parameters are illustrative. No CHI participant calibration occurred. Recognition and post-recognition responses are modeled for studied targets. Foils are checked in external counts only.

For binary Y and balanced cells the display contrast is mean[2(2X−1)Y]. Joint uses Y=IE. Agreement uses Y=I when S=1 and 1−I otherwise, equivalent to reported ideation matching actual elaboration. Phase 3 discrimination equals twice the display contrast for I because the two actual agreement strata have equal weight. This identity fails under arbitrary imbalance. The AH→HH and HA→AA columns measure changes in each specific error with complete synthetic answers.

The .55 shift targets agreement, so high agreement detection and negligible discrimination shift are expected. At 96 × 48 with 96 families the complete-response means are +10.12, −1.04 and −.48 percentage points for agreement, discrimination and joint accuracy. This counterexample separates estimands. It does not establish which process occurs in human writing.

## Precision and failure modes

For a miss, ask with probability q independently, logging the draw before the answer. For recognized targets always ask. With sampling indicator Z and inclusion probability π, replace Y by b + Z(Y−b)/π. Given full responses the randomization expectation equals Y. The design variance contribution is (1−π)(Y−b)²/π. For binary responses b=.5 minimizes the worst case over Y. This is a fixed difference estimator. It does not impute an individual answer.

design.csv uses b=0. Crossed intervals use centered influence sums by writer plus family minus their intersection and t with the smaller group count minus one degree of freedom. These are approximate. Null rows report coverage, other rows report exclusion of zero. Refusal stress selectively removes more incorrect answers and more display-1 probes among misses. Its zero coding is deliberately naive. Lower and upper are extreme assignments for sampled refusals after weighting, without uncertainty over unsampled cases. Under the .55 shift at 96 × 96 × 48 with q=.25, the agreement estimate falls from +10.12 points in full data to +6.36 points with refusals. Mean weighted extremes span −1.33 to +19.12 points. The direction is unsafe under unresolved refusal.

efficiency.csv uses separate seeds and a weaker .20 shift. At 25% follow-up centering lowers RMSE against the same panel's full agreement contrast from 2.17 to 1.52 points. The nonzero rate rises from 29.4% to 43.2%. With complete probing it is 75.6%. At q=.25, centered null exclusion is 6.2% over 500 panels. This is a precision cost even when sampling is unbiased.

holdout.csv reports zero-exclusion rates for both null and shift using centered estimates. A 128-writer, 128-family, 48-target panel with full probing gives 85.0% exclusion at the weak shift (MC SE 1.60 points) and 5.2% under null. A 112-writer version gives 81.8% and 5.4%. These are 500 repetitions per cell, without attrition, in one generator. Neither result defines a minimum sample. Exploratory choices are not a preregistration.

auxiliary.csv evaluates Brier loss after answers for joint correctness. It excludes all correctness labels from features. Stable and adversarial streams share responses. The generator explicitly makes confidence informative then reverses that relationship, stressing calibration. Combined time and confidence changes from .150 to .321 versus .198 without them. Never use these simulated values to recommend a real-time warning or infer that confidence is harmful.

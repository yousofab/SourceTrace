# SourceTrace 19 | Does an AI label change source reports?

30 December 2026 · [فارسی](REPORT.fa.md) · [Interactive results](results.fa.html) · [Rehearsal](index.html) · [Protocol draft](protocol.md) · [Validation summary](summary.csv)

**Status.** A design study and offline technical rehearsal. All effects of advice here are simulated. The empirical check randomizes artificial labels over existing open recognition trials. No new human effect, causal brain mechanism, live AI behavior or participant diagnosis is inferred. The earlier public pilot is unchanged.

## Research question and boundary

Phase 17 showed that a report process can mimic retrieval loss even with latency. Phase 18 found a parietal group contrast in a word study but no clear improvement beyond behavior, and uncertain transfer to objects. Here we manipulate the *label* of an otherwise scripted suggestion, sometimes remove the suggested option, and test a different aspect of the studied event on separate items. The main estimand is a randomized label-by-option interaction. Whether that interaction reflects compliance, a decision criterion or altered retrieval remains open.

Read the task and results HTML locally after downloading. The former contains Persian and English, embedded fonts, two designs and a separate word rehearsal. Use dummy responses only. Export is optional. No server, personal details, EEG acquisition or recruitment. Never publish exports.

## Reproduction

Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Node 24 and Chromium on Linux. Keep p14/core.js and p14/index.html next to p19 as supplied. Run from p19 with assertions enabled.

    python -m pip install -r requirements.txt
    python reproduce.py
    python review.py /absolute/path/to/private/dummy/files

Optional full checks require the phase 18 per-trial cache for the open Kulin data, Playwright and local Chromium. For a fresh word cache use [phase 18](../p18/README.md) or run only its acquisition and extraction steps shown below from p18 with its dependencies. Use a new private cache outside the repository. This operation downloads about 4.59 GB. The extractor removes its verified spool EEG copy after successful processing.

    export ST18_CACHE="$HOME/sourcetrace18-cache"
    python -c "from reproduce import *; metadata(); [(download(s),process(s,True)) for s in subjects() if not (cache/(s+'.csv')).exists()]"
    cd ../p19
    python -m pip install playwright
    python -m playwright install chromium
    python reproduce.py --negative --browser

CHROMIUM can specify a system browser. Optional switches work separately. The wrapper recomputes tables and both HTML pages in a temporary directory, compares bytes and verifies the contrast algebra and 3,000 schedules. Numerical versions can affect exact replication. Browser tests exercise six complete language/mode paths, event checks, duplicate files, eight corruption types, local downloads, clearing state, network silence, chart controls and narrow screens.

## Observable effects before mechanisms

Let N, G, A denote no guess, anonymous guess and AI-labeled guess. S, R, C indicate standard source, replacement source and spatial context. For each probe define costs g and a as the N accuracy minus G and A accuracy respectively. Analyze the six costs in the order GS, GR, GC, AS, AR, AC. The working choice model in [model.py](model.py) has four columns.

| Signature | Pattern of accuracy loss |
|---|---|
| m, shared cost | Every cued probe |
| b, source cost | Both source probes under either cue |
| s, available suggestion | Standard probe under either cue |
| l, label interaction | AI-labeled standard probe only |

The restricted model gives m = (gC+aC)/2, b = (gR+aR)/2 − m, s = gS−gR and **l = (aS−aR)−(gS−gR)**. Outside the restrictions these are operational contrasts only. In particular l equals accuracy(GS)−accuracy(GR)−accuracy(AS)+accuracy(AR). It does not depend on the no-guess baseline. Check aR−gR and aC−gC before interpretation. The design matrix ranks are 2 with standard tests, 3 after replacement and 4 after context. An extra criterion effect specific to AS duplicates the label column. Even with perfect precision its coefficient and the label effect have only an identifiable sum. If that nuisance can range from −δ to δ, the remaining label contribution ranges from l−δ to l+δ before sampling error.

The [tests](check.py) also construct two equal-distribution counterexamples with identical random draws across choice, latency and ERP. A reporting process that reproduces the joint shared signature is observationally equivalent to memory change. A label-specific criterion reproduces the putative reliance signature. The outside-model stress cases count **every** committed mechanistic interpretation as unjustified. Confidence and consensus do not resolve these cases.

## Simulation details and audit

[Recovery](recovery.csv) · [Count matrices](confusion.csv) · [Fresh validation](validation.csv) · [Precision](precision.csv) · [Negative control](negative.csv)

1. Seed 1901. Balanced layout only, six critical trials per cell per person. Compare null, four pure signatures and their equal mixture with equal prior weight. Each signature uses a common amplitude grid of .04, .08, .12 and .16. The true off-grid amplitude is .10. Within a simulated cohort two equal groups have baseline source, replacement and context probabilities (.76,.74,.71) shifted by ±.05 and costs scaled by 1±.20. Draw independent cell counts conditional on group. Sample sizes 32, 80 and 160 in the reference setting. Stress runs use 80. There are 2,000 cohorts per generating row, 88,000 unique cohorts total. Methods reuse cohorts.
2. Gaussian summaries represent increased standardized log latency and decreased parietal amplitude. Presumed loadings on (m,b,s,l) are (1,1.5,−1,−1) and (2,0,0,0), respectively, times the choice design. These are speculative stress assumptions, not estimated neural signatures. Auxiliary cell errors have variance 1/(6n). The working choice variance is .21/(6n). Contrasts reuse the no-guess baseline, giving diagonal factors 2 and matched cross-cue factors 1. Channels are modeled independently. Use a Gaussian working likelihood, marginalize amplitudes in log space and abstain unless model probability reaches .90. The guard requires agreement across choice, choice plus RT and the joint fit. Raw counts use the full cohort denominator.
3. Stress tests shrink shared context and ERP loadings to 20%, remove auxiliary effects, add .20 SD to AI standard latency, add .22 SD to all ERP differences, or introduce the exact aliases. After observing the failure under ERP shift, we integrated out independent zero-mean normal nuisance offsets (SD .25 shared across ERP costs and .15 on AI standard RT) by adding their covariance. These scales were chosen during development. Because the common offset competes with the shared ERP signature, accuracy can fall when the original model is correct.
4. Seed 1903, 84,000 **new simulated cohorts** across seven settings with 80 people and equal model weights. Offsets include +.13, +.22, +.31, −.18 and combined +.17 ERP with +.12 latency. At +.22, wrong decisions fell from 59.04% to 0.75%, abstention rose from 20.53% to 41.70%, correct calls rose from 20.43% to 57.55%. In clean data correct calls fell from 69.18% to 57.88%. Weak context still produced 4.50% errors and 51.03% abstention. The agreement rule additionally requires a matching choice-only call. This is post-development sensitivity analysis. The initial benchmark and the new validation are separate, neither external human validation.
5. Seed 1902. Planning simulations use person-level paired contrasts and two-sided 95% Student intervals. Each of 36 cells includes 2,000 cohorts, with baseline uniform fluctuations ±.08, generic costs (.05,.02,.01), AI costs (.05+effect,.02,.01) and additional independent uniform AI standard variability ±.04. A crossed-item study, lapses, carryover and dropout could require more participants. At n=80, a ten-point effect yielded 67.05% power balanced and 79.30% focused. A five-point effect yielded 22.20% and 27.00%. Null rejections were 5.85% and 4.10%. Monte Carlo SE for a single proportion at 2,000 runs is at most 1.12 percentage points. No fixed enrollment target follows.
6. Seed 1904. Use only old test words with positive RT and ≤150 µV swing from [Kulin et al., OpenNeuro ds009147 v1.0.0](https://doi.org/10.18112/openneuro.ds009147.v1.0.0). Cite their associated manuscript *Production modulates neural correlates of memory encoding but not retrieval: ERP subsequent-memory and remember/know evidence for the production effect*. One of 28 had 44 eligible trials. The other 27 provided 5,772 old-word trials. In each of 5,000 randomizations per design, draw 54 per person without replacement, keeping old-hit status, log RT and parietal ERP together. Standardize the latter two per person on the eligible pool for this permutation diagnostic only. Artificial assignment yielded two-sided label false positives of 4.60% and 5.08%. The adjusted classifier in the balanced design selected a non-null pattern in 0.24% and abstained in 98.46%. Different statistics answer different questions. Repeated permutations are conditional on these same people. No advisor, replacement or context effect was measured in this study.

## Focused evidence review

* Zindulka et al., [CHI 2026](https://doi.org/10.1145/3772318.3791494) examined attribution after actual AI-assisted generation. Our task isolates a displayed advisor label with neutral groups as original sources. Generalization to co-writing remains an empirical question.
* [Slip Through the Chat, IUI 2025](https://doi.org/10.1145/3708359.3712112) studied false information in conversations. We hold advice content rules constant and avoid live generation. [Gallegos et al., 2026](https://doi.org/10.1093/pnasnexus/pgag008) studied persuasion, motivating a two-sided label test without assuming the direction.
* [McCloskey & Zaragoza](https://pubmed.ncbi.nlm.nih.gov/3156942/) and [later performance-level work](https://pubmed.ncbi.nlm.nih.gov/24203521/) motivate a replacement probe and inspection of control difficulty. Replacement may change retrieval strategy.
* [Brodwolf & Meier, 2026](https://doi.org/10.1037/xhp0001442) motivate treating location as its own memory target. Relative slot is not a validated proxy for source integrity.
* [ERP multiverse sampling, 2025](https://pubmed.ncbi.nlm.nih.gov/40934977/) and [recognition ERP meta-analysis](https://pubmed.ncbi.nlm.nih.gov/37434046/) motivate a separate localizer and sensitivity analyses. Neither supplies our simulation parameters.

This is a targeted methods review, without pooled effect estimates or a claim of priority.

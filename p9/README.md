# SourceTrace 09 · Is posterior-guided probing worth it?

28 December 2026 · [Offline app](index.html) · [Persian reports 1–9](Reports.fa.html) · [فارسی](REPORT.fa.md)

**Decision.** Keep fixed randomized half-probing as the low-burden rehearsal default, use the augmented estimate as a sensitivity analysis, and keep the full arm. We did not find a clear benefit of adaptive choice for decay. This is a negative simulation result under a restricted action space. No new human data, sample-size guarantee or claim of equivalence.

## What was implemented

Download raw index.html and open locally. Both weights of B Nazanin are embedded as WOFF from the supplied fonts. The short demo uses two target pairs and two foil pairs total. Disable demo for 32 writing tasks, 40 recognition judgments and two sessions. Save the private checkpoint after the immediate block and return after 168 hours from writing completion. v7 checkpoints are incompatible. Data remain plaintext, including text, allocations and random draws. Use test codes. Partial trials restart. The reader task remains unchanged. This is a prototype for feasibility review.

The [policy](policy.js) is shared by the browser and the simulations. Within each session pair two targets with identical offer labels I,E and format F. T is session. At the first encounter after recognition, select one member to receive the two source questions and confidence probe. Log both probabilities at this decision, using the complement for the reserved second member. Preserve original ordering. Pair foils by T and F and select with equal probability. Full asks all targets and foils. No skipping of writing, recognition or visits. No eligibility based on recognition. A half-budget writer answers 20 instead of 40 probe sets. Sampling does not randomize the original offers again.

Selection sees only already recorded use A,B from writing, the candidate conditions and earlier probed idea answers. It never uses future test responses. Unsure and declined do not update. If a pair has missing writing data use equal selection. Unencoded rows do not update the model. The simulator has no writing skips. Draws are saved at initialization. Random and adaptive choices are paired in simulation but not synchronized across separate browser runs.

## Bayesian rule

[Phase 8](../p8/README.md) supplies the eight-trait generator. The reduced inference model retains memory m, delay decrement d, cross-stage loading c and tilt b. Their independent uniform priors use the Phase 8 centers and half-ranges. Three-point Gauss–Legendre quadrature per axis gives 81 weighted states. This is an approximation to continuous inference. The binary yes probability is

    L = .5 + .5 [(m − T(d + .12 F))(2A−1) + c(2B−1) − b].

The .12 is a working assumption, explicitly false in the zero scenario. The model omits item, topic, style, serial drift and informative nonresponse. Posterior weights multiply by L or 1−L then normalize. The one-step objective in bits is

    H(E[L]) − sum over (m,d) of p(m,d) H(E[L | m,d])

where H is binary entropy, expectations use the current grid weights and c,b are integrated out. This targets the pair (m,d). The joint objective can prefer baseline precision over decay. No long-horizon optimality is assumed. The entropy identity is checked independently by integrating posterior target entropy over both possible responses.

| Mode | Probability of higher-gain candidate |
|---|---:|
| Fixed random, response-independent within pair | .50 |
| Prior only, scores frozen at prior | .75 |
| Adaptive, scores refreshed | .75 |
| Guarded, introduced after first analysis | .60 |
| Greedy stress comparator, simulation only | .98 |
| Robust likelihood stress comparator, simulation only | .75 |

Equal gains split evenly. Robust mixes in 14% fair guesses in the working likelihood. This is not a maximin implementation. The full reference uses twice the probe budget. The browser outputs posterior means and grid SDs in m,d,c,b order. They are model-dependent summaries, not validated individual scores.

## Audits

[Initial cohort](comparison.csv) uses 16 independent banks × 256 synthetic writers per scenario, seeds 93000 + 100 × scenario index + bank index. Each set of writers and potential reports is reused across policies with common random numbers. Scenarios in order are clean (includes ordinary missingness), stress (contaminants and selective missingness) and zero effect. A second 12,288-writer [evaluation](holdout.csv) uses seeds starting at 97000. Scenarios are synthetic. Outcomes are assumed invariant to previously omitted questions, including fatigue and learning. The same schedule was used during development. Fresh seeds provide simulation replication only.

In clean conditions fixed and adaptive decay RMSE were .031208 and .031218. The paired MSE difference interval spans zero. Even full probing produced only r=.128 for decay. Adaptive changed just .252% of target selections relative to frozen prior. Most paired candidates have similar recorded uptake and a common T,F. The action space is small. This is consistent with weak adaptation and does not establish that Bayesian design generally fails.

[Sampling audit](sampling.csv) evaluates each writer's contribution to the delayed offer discrimination interaction relative to that writer's complete 16 delayed targets. Let y be the idea answer minus .5, with unknown/decline set to zero solely for this sensitivity score. Preserve original response codes separately. The coefficient is (2I−1)(2F−1)/4. Multiply each contribution by selection indicator R divided by its logged inclusion probability p. Simple weighting can amplify noise. Greedy allows weights of 50. Adaptive caps at four and guarded at 2.5. The complete reference is an observed-report midpoint score, not the hidden binary outcome used in Phase 8 planning.

The revision stores predicted centered scores h for **both** candidates before either answer. Replace R y/p with h + R(y−h)/p. This is unbiased for fixed potential scores under known randomized sampling, even with imperfect predictions, because h is fixed before the draw. It cannot correct selective refusal, participant loss or changed future responses. In the full mode p=1. The session JSON contains pick, posteriorSummary and sensitivity. No individual sensitivity score is a probability.

In the fresh clean cohort RMSE of the contribution was .45845 fixed simple, .44549 fixed augmented, .48854 adaptive augmented and .45185 guarded augmented. For fixed augmentation versus fixed simple the mean paired MSE difference was −.01172, descriptive 95% t interval [−.01523,−.00821]. Intervals use bank-level paired means with 15 degrees of freedom. No multiplicity adjustment. Comparisons among augmented variants are descriptive. No direct inference to group power or human memory. An independent pilot must check reactivity, dropout, time saved, device behavior and prespecified outcomes.

## Reproduction and limits

Run sh p9/run.sh from the repository root with the Phase 8 dependencies, pandoc and fontTools. [build.py](build.py) derives the page from v7. [reports.py](reports.py) collects the nine Persian reports. Markdown on GitHub follows GitHub typography. Use the downloaded HTML for the embedded font. Fonts are present inside p6, p7 and p9. The p7 build preserves the embedded CSS. Tests use the actual page script with a lightweight DOM, both languages, five selectable modes, checkpoints and reader runs. A graphical browser was unavailable. No claim of visual QA, human validation, ethics clearance or registration.

## Focused evidence review

- [Cognition parameter inference via BED, 2026 preprint](https://arxiv.org/abs/2607.28894) motivates information-based selection. Our small discrete grid avoids learning a design network.
- [Effects of priors in ADO](https://doi.org/10.3758/s13428-024-02410-7) motivates a frozen-prior comparator.
- [Bias in adaptive psychometric designs](https://www.sciencedirect.com/science/article/pii/S002224962500001X) motivates evaluating estimation separately from selection utility.
- [Maximin robust BED, 2026 preprint](https://arxiv.org/abs/2603.14094) motivates misspecification checks. We evaluate limited perturbations.
- [The AI Memory Gap](https://arxiv.org/abs/2509.11851) motivates delayed human–AI attribution. Our contrast concerns offers and standardized displays. No participant-level CHI data were used.

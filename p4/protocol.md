# Decision record and experimental protocol draft

## Evidence refresh

Search scope on 23 December 2026 included direct delayed AI attribution, repository mirrors, joint source monitoring, crossed prediction, informative missingness, response time and confidence. This targeted review is not exhaustive.

- [Zindulka et al., CHI 2026](https://doi.org/10.1145/3772318.3791494), §3.4.2. The source questions followed a positive recognition judgment. [OSF](https://osf.io/dvkj9/) and the [evaluation server](https://git.inf.uni-bayreuth.de/hci-ai/the-ai-memory-gap/ai-memory-gap-evaluation) remain inaccessible through the retrieval service. Exact-name GitHub search found no verified mirror. [Issue 1](https://github.com/yousofab/SourceTrace/issues/1) remains open.
- [GenAI academic source monitoring, December 2026](https://doi.org/10.3390/encyclopedia6120283). Measure documented assistance separately from personal authorship and credit.
- [Memory for a partner's knowledge, 2026](https://doi.org/10.3758/s13421-026-01944-9). Partner expectations motivate explicitly testing guessing and reporting tendencies.
- [Schaper et al.](https://doi.org/10.3758/s13421-025-01757-2) and [Ford & Nieznański](https://doi.org/10.3758/s13423-025-02702-9). Separate item status, each source response and the joint distribution. No person linkage across studies.
- [Biometrics, 2025](https://doi.org/10.1093/biomtc/ujaf038). The double-sampling idea motivates a randomized second observation stage. Our estimand is a mean contrast, not the paper's quantile effect.
- [Westfall et al.](https://pubmed.ncbi.nlm.nih.gov/25111580/) and [Cameron et al.](https://doi.org/10.1198/jbes.2010.07136). Vary prompts as well as writers. [Vehtari](https://users.aalto.fi/~ave/modelselection/CV-FAQ.html) motivates evaluation at the intended generalization unit.
- [Response time and unequal variance, 2026](https://doi.org/10.1016/j.isci.2026.114998). Evaluate timing as an auxiliary measurement, with transfer to writing unconfirmed.

## Before recruitment

1. Obtain appropriate ethics review and consent. Use nonpersonal prompts, coded logs and voluntary responses. Keep free text outside Git. Test burden with a small feasibility cohort before committing to 48 targets or a return visit. Schedule no automatic monitoring.
2. Balance the four actual workflows. Preserve assigned assistance, actual usage and ambiguous cases separately. Validate comparable keyword and final displays for length, diagnosticity and difficulty. Use unexposed readers to measure inference from style.
3. At day seven obtain old/new judgment on a neutral common paraphrase with matched novel foils. Conceal display assignment until this judgment. Preserve guesses and uncertainty. Ask two binary assistance questions in counterbalanced order before confidence. Record time separately. Foils must not reveal that a follow-up denotes a target. Prevent selective follow-up from cueing participants. Randomize blocks to test whether follow-up itself alters later reports.
4. For the pilot retain full probing. For a lower-burden arm include all recognized cases and random follow-up on 75% of misses. Record eligibility, random draw, inclusion probability, refusal and dropout separately. Never silently treat an omission as a wrong answer. Keep trial-level response and stimulus identifiers in controlled storage.
5. The Phase 3 discrimination interaction remains primary pending preregistration. Agreement, directional mirror errors, joint accuracy, recognition and foil errors are separate. The planning rates for agreement cannot power the discrimination claim. Set meaningful effects, multiplicity strategy and missingness bounds before an independent confirmatory run.
6. Do not recruit on the current grid alone. Test additional generators, participation costs, baseline variability, carryover and writer dropout. Disclose all endpoint changes and use a separate confirmatory seed block. A methods paper can address identification and sampling without claiming human AI efficacy.

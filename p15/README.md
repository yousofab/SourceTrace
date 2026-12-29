# SourceTrace 15 | Can we distinguish persuasion from stabilization?
[Persian results](REPORT.fa.md) · [Prospective protocol](protocol.md) · [Participant drafts](sheets.html) · [Simulation table](recovery.csv)

All results synthetic. The Phase 14 instrument stays fixed. The public demo is deliberately unchanged. No unattended enrollment, cloud submissions or individual labels.

## Supervised station
Tested with Node 24, Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. No npm dependencies. Run from p15. Use a private, unsynced folder on an encrypted local filesystem supporting hard links, outside the project. Test only with dummy answers before institutional review. Never use public shared machines. For Windows run Start.cmd with Node 24 installed, or run the command below with an absolute path of your own.

    node station.cjs "D:\PrivateStudy\Visits"

Open the printed loopback address in a current browser on the same research computer. Select Local pilot, complete the reviewed consent process, then choose deposit or leave. Stop with Ctrl+C. The short-lived address allows writes while running. Keep it private. Files have the existing pilot14-v1 contract. Do not mix with other visits, cloud or public data. A receipt is the UUID. Operator verifies one eligible visit per person. The app cannot authenticate a person or verify consent independently. Empty the browser between visits. Use ../p14/dashboard.html locally to open reviewed files and view intervals and calibration. Delete all copies on withdrawal per protocol.

## Analysis
Use a screened folder of *.st14.json files. Optional separate tally JSON maps each language to [eligible starts, completions, privacy incident boolean]. Example {"fa":[20,17,false],"en":[20,16,false]}. Keep all real files outside Git. Results stay on stdout. Without denominators the feasibility outcome is unknown. A pass never authorizes recruitment.

    python analyze.py "D:\PrivateStudy\Visits" "D:\PrivateStudy\tally.json"
    node test.cjs
    node flow.cjs
    python check.py
    python model.py

The last command regenerates recovery.csv. Seeds 15029 and 15030. Every cell contains 1000 cohorts, lists sampled uniformly. The simulator preserves list assignments and fixed 24-item exposure. Trial order is irrelevant under these stationary generators. Person and item variation affects initial reports. Simulated confidence is dichotomous. Stress adds person and item effects on revision, random conflict slopes for conflict models and preferential removal of low-confidence flips. This does not model dropout, fatigue, language-specific behavior or temporal switching.

## Reading the outputs
For each eligible initial–final binary pair with confidence, fit logit P(flip) = intercept[confidence] + beta[confidence] × exposure. Ratings 3–4 are high, 1–2 low. Repeat sets both slopes to zero, common ties slopes, gated frees both. Main comparisons use no guess as reference, separately for conflicting and agreeing guesses. Pooled comparison uses agreement plus no guess as reference for conflict. Array order in analyze.py is pooled, conflict vs none, agreement vs none. Rows high then low, columns reference then exposed. The unrestricted slopes give direction. A gated choice alone does not establish stronger effects at low confidence.

Half-success and half-failure smoothing per cell. Shared slope estimated by matching smoothed margins via bisection. Score = −2 raw log likelihood at smoothed estimates + k log(number of pairs), k = 2,3,4. This is a BIC-like descriptive heuristic ignoring clustering. It is not a Bayes factor. Withhold if fewer than 20 sessions in analysis, fewer than 8 pairs in a cell, fewer than 10 flips or nonflips, or score gap below 2. Exploratory thresholds, no inferential coverage guarantee. The agreement-only flag requires repeat for opposition vs none and a non-null agreement model with both unrestricted slopes negative. A flag is a pattern, not acceptance of a null.

CSV forced columns and first three choices use the pooled reference. neutral columns compare opposition vs none. agree columns compare agreement vs none. Counts include abstentions. Bias and RMSE are pooled unrestricted slopes minus conditional generating slopes, including misspecification and noncollapsibility under stress. Agreement-only is an out-of-family challenge with agreement log odds shift −2. Simulation-only reject is the two-sided 5% one-sample t rule across per-session signed changes from v14, conditional on a generated bank. mcse uses the binomial plug-in approximation. For 1000 trials maximum SE is 1.58 percentage points. Values of 1 do not imply certainty. No universal power claim.

Language screen equally weights shared item × idea × writing strata with at least five binary answers per language. Report coverage first. It does not match latent ability or test invariance. No pooled inference.

## Evidence and limits
- [CHI 2026, AI Memory Gap](https://programs.sigchi.org/chi/2026/program/content/222504) and [study abstract](https://arxiv.org/abs/2509.11851). Their authors create content. Our observers judge fictional cases.
- [Wilson & Collins](https://elifesciences.org/articles/49547) motivates recovery matrices and parameter checks. [2026 memory model study](https://www.sciencedirect.com/science/article/pii/S0022249626000465) separates group from individual recovery.
- [Westfall et al.](https://pubmed.ncbi.nlm.nih.gov/25111580/) motivates shared stimulus effects. [Pilot guidance](https://pmc.ncbi.nlm.nih.gov/articles/PMC10998328/) motivates feasibility gates distinct from hypothesis tests.
- [Language DIF study](https://doi.org/10.1186/s40468-025-00403-7) motivates effect sizes and matching before claiming comparability. Focused review, not systematic evidence synthesis.

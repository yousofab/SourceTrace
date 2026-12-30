# SourceTrace 16 | Does an uncued report depend on an intervening test?

[Persian report](REPORT.fa.md) · [Protocol draft](protocol.md) · [Monte Carlo audit](audit.csv) · [Identification check](sensitivity.csv)

## Review kit
No recruitment, no real participant responses. The public demo and v14 registry stay separate. Use Node 24, Python 3.12, NumPy and SciPy. From p16, use a private unsynced absolute directory outside the project on encrypted storage. First command prints one random bearer code for all visits. Run once per dummy participant. Second command serves all issued codes.

    node station.cjs /absolute/private/path invite
    node station.cjs /absolute/private/path
    python analysis.py /absolute/private/path
    node test.cjs
    python check.py
    python simulation.py
    python diagnostics.py

Windows Start.cmd issues a code and serves. Resume.cmd serves only. Visit http://127.0.0.1:8616/ on that device. Never put a code into a URL. Time windows use server deposit time. If you miss day one, day seven still opens. Refresh discards unfinished work. POST /visit accepts open, save or withdraw. Only a separate final click sends answers. The server stores hashed code filenames, randomization, language, consent version, time and answers. Open returns task conditions only at baseline and shuffled-by-client IDs for follow-up, never prior answers. Withdrawal deletes the live file, including an unused invitation. No backups are managed. Stop server before analysis. Keep all data outside Git.

Optional network adapter: set ST16_ORIGIN to the exact HTTPS study origin without trailing slash and proxy its root and /visit to the loopback server. Use a single process, approved host, HTTPS, explicit access control, limited request rates, no body logging or caching, storage encryption, expiry and tested deletion across backups. Review proxy logs and response timing. No hosted endpoint activated or tested. Codes are bearer access, not identity proof. Anyone with one can delete or deposit. A person can inspect locally delivered study material. Not hardened against deliberate participants.

## Statistical implementation
For each person, arm and wave model binary flips relative to the initial pre-guess answer. For y flips among n valid pairs, y given p is binomial(n,p), p given mu,k is Beta(mu*k,(1-mu)*k). Integrate p analytically. Uniform prior over 160 midpoint values for mu and equal weights for k in {2,5,12,30,100}. Combine independent marginal posterior grids to compute superiority, splitting grid ties. These are exploratory marginal probabilities. Repeated observations, shared individuals across arms, item effects and visit correlations are not jointly fitted. The model does not infer a latent strategy per person.

Analysis keys None, 0, 1 are combined, neutral and simulated peer within each language. Wave 7F was withheld on day one, 7R assigned to day one even if missed. Counts are flips, valid pairs, eligible initial binary responses in order absent, opposed, agreeing. Intervals are equal-tailed 95% marginal. Worst-case raw risk difference bounds include all deposited baseline records still present, assign every missing final answer adversarially and omit nonbinary baseline responses. The paired retest contrast is descriptive among dual returners with usable cells. frame_DID compares the two day-seven fresh opposition contrasts. Guess matrix rows are no-AI guess, AI guess and absent. Columns add unsure and skip. Accuracy counts list correct, valid, unsure and skip, by withholding then retest assignment.

## Audit
simulation.py seed 161230. Day-seven design stress test only. 500 replicates per scenario and size. Initial binary accuracy .72, person intercept SD .7, conflict slope mean 1 SD .55 where active. Retest-only adds 1.6 log odds to opposition on actually retested items. Stabilization subtracts 1.5 on agreement. Day-one and day-seven retention each .8 except selective day-seven return. Six percent missing final answers. The transient scenario has zero delayed cue effect. No immediate data generated in this audit. all and fresh refer to pooled and withheld subsets. opp and agree are fractions above .95 posterior directional support, RD is mean opposition minus absent. Maximum Monte Carlo SE 2.24 percentage points. Simulation computes every cohort before operational sparse-cell withholding. No power guarantee for humans.

diagnostics.py seed 16. A separate complete three-wave generator uses person heterogeneity, confidence, simulated framing and carryover. For uniform U and baseline flip risk q, increased risk r >= q, a flip at U < r is identical to a flip at U < q followed by an extra report flip for q <= U < r. This deliberately observationally equivalent construction addresses binary reports only. It does not simulate the auxiliary guess recall probe. Grid doubling and replacing k with {5,20,80} changed the 7F risk difference by at most 0.0000001 and 0.00237 respectively in these 300 cohorts. Sensitivity is scenario-specific.

## Focused review
- [CHI 2026 AI Memory Gap](https://arxiv.org/abs/2509.11851) studies creators. Our fictional observer task limits generalization.
- [Chan et al.](https://arxiv.org/abs/2408.04681) motivates a one-week window. No generative interview is used here.
- [Edelson et al.](https://pubmed.ncbi.nlm.nih.gov/21719681/) separate temporary and persistent social errors. [Recent human and AI influence research](https://pubmed.ncbi.nlm.nih.gov/43085739/) motivates testing labels separately.
- [McCloskey and Zaragoza](https://pubmed.ncbi.nlm.nih.gov/3156942/) caution against inferring impairment from reports. [Repeated event research](https://pubmed.ncbi.nlm.nih.gov/42809198/) motivates separating response formats.
- [Roediger and Karpicke](https://pubmed.ncbi.nlm.nih.gov/16507066/) motivate a withheld subset. [Stan partial pooling](https://mc-stan.org/learn-stan/case-studies/pool-binary-trials.html) motivates the hierarchical model. Our implementation uses grid integration.

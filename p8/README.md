# SourceTrace 08 | Synthetic participants on the real v7 schedule

28 December 2026 · [فارسی](REPORT.fa.md) · [Power](power.csv) · [Recovery](recovery.csv) · [Missingness](missing.csv) · [Follow-up](followup.csv)

**Decision.** Rehearse four-list blocks, record uncertainty separately and prioritize missingness checks over individual scores. This is a hypothetical population simulator. No identified person, calibrated human twin, new CHI records, external API or recruitment. All coefficients are design assumptions. The v7 card is standardized and can differ from a draft.

## Running

From the repository root with Python 3.12, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0 and Node 24:

```sh
python p8/participant.py --list 117 --language fa --seed 888 --stress > /tmp/synthetic8.json
sh p8/run.sh
git diff --exit-code -- p8
```

The first command exports a labelled synthetic envelope with settings, hidden truth and v7 session. Use en or fa, list 0–255 and effect 0, -.06, -.12 or -.18. Omit --stress for the clean generator. Never pool synthetic exports with human data. Text is a placeholder. Language switches the interface only. Download p7 and p8 together. [bridge.cjs](bridge.cjs) evaluates trusted repository JavaScript only. It imports the actual queues and triggers the writer and test controls using a minimal DOM and simulated clock. [Replay](replay.csv) checks every list once, alternating language, 8,192 writing and 10,240 test records including foils. It verifies source order via outcomes and idea latency, both uses, recognition, confidence and legacy summary counts. No visual browser or real seven-day delay is implied.

## Model

[model.py](model.py) draws eight independent uniform writer traits. Midpoints ± half widths are baseline diagnosticity .54±.10, delay decrement .12±.055, cross-stage loading .065±.05, unaided tilt .035±.06, order sensitivity 0±.065, uptake propensity .75±.20, within-block drift 0±.045, log latency offset 0±.27. Uptake is a behavioral proxy. Tilt is not subjective ownership. Drift represents a possible learning or fatigue signature, without explicit belief updating. No neural or text model.

I and E denote offers, with independent uptake conditional on propensity and zero use without offer. A and B denote simulated uses, recorded without error. On old items the mean signed idea report before omissions is

    (m − d T + effect F T + topic × (.12 + .55 T)) × (2A−1)
    + c × (2B−1) − b + style × (2J−1) + drift × position + item

F=1 denotes sentence and F=0 fragment. T=1 is delayed. Position runs from −.5 to .5 within the actual 20-test queue. Topic and item offsets are uniform ±.13 and ±.035, shared within each generated bank. Binary reports use (1+mean)/2. Foils have a separate baseline. Recognition precedes both source responses and never suppresses a probe. Draft reports have their own loadings. Confidence and lognormal latency depend on absolute evidence. Their relation to latent memory is built into this simulation. Stress adds 14% random fast high-confidence idea answers and selective omission. Only the idea response has simulated refusal and uncertainty. Recognition and drafting remain simplified. No semantic processing, genuine trust measurement or language effect.

## Group estimand and allocation

The planning contrast is the day-seven difference in P(yes to idea use) between idea-offer and no-offer trials, under sentences minus fragments. Equivalently under balanced binary assignment it is the Phase 3 match contrast indexed by **offers**. Actual uptake is incomplete. This is not a causal effect of accepting help, an ownership estimate or an original-final-text comparison. The target averages over writers and generated banks. In the clean model it equals .75 × effect. [Power](power.py) scores the latent binary answer before uncertainty or refusal. Real v7 records do not reveal it. This optimistic planning scenario is not an analysis plan for incomplete data.

Serial uses lists starting at zero modulo 256. Random draws lists with replacement. A quartet fixes a random base with bits 4 and 5 cleared and permutes offsets 0,16,32,48 among four writers. For example lists 3,19,35,51 rotate each topic through all format × delay conditions. Keep block IDs and randomize order. Four successive ordinary list IDs do not guarantee this property. Quartet is a balance guarantee, not a demonstrated precision gain. Within a writer topic still coincides with condition.

Intervals use two-sided .05 t tests on writer contrasts or quartet means. Simulations regenerate eight topics and 64 items per panel. Shared effects and list imbalance can invalidate naive intervals. Coverage is audited empirically under these assumptions only. No population inference to new prompts is certified. The 15,000-panel grid crosses three policies, five sizes, two coefficients and 500 seeds per cell from independent streams. Four fresh 1,000-panel checks use 256 writers and quartet assignment. At −9 percentage points detection is 81.8% with Monte Carlo SE 1.22 points and coverage 94.6%. At −4.5 points it is 33%. The null rejection rate is 4%. No minimum n follows. A pilot must estimate use, topic interaction, completion and response distributions.

## Individual inference and stress

[recover.py](recover.py) compares three ridge estimators trained on 8,192 writers each. Hyperparameter 50 is fixed. Features aggregate observable response products, drift, reported use and recognition. Auxiliary adds confidence and log time. Augmented mixes clean and contaminated writers, random log device offsets and 30% confidence reversals. Each evaluation population contains 4,096 new writers with independent seeds and new offsets shared within groups of 256. All groups use the same v7 bank structure. Features cannot access hidden traits or the unobserved binary responses. Skill = 1 − MSE / MSE of the training-mean prediction. Correlations alone can hide calibration failure.

For baseline diagnosticity, auxiliary clean skill .591 falls to −9.042 after a 1.6× time shift plus reversed confidence coding. Augmentation yields .336 and .214 respectively. The response-only model scores .266 and .303. In the contaminated world augmentation improves skill from .156 to .319. Prefer response-only if scale coding is unverified. The reversal is a deliberate instrument failure. Audit coding first. Neither approach reliably recovers individual drift or decay. No formal independent model-selection cohort after these comparisons.

## Observation process

[missing.py](missing.py) and [followup.py](followup.py) share the same 500 additional 256-person panels. Ordinary omissions combine unsure and refusal for the purpose of bounding a hypothetical binary answer. Attrition adds writer dropout depending on baseline memory. Selective omission additionally hides 35% of sentence errors relative to idea use. The observed four-cell contrast changes from a full −8.86 points to +4.34 points. Bounds assign each unknown answer to the extremum permitted by its contrast sign. Even ordinary omissions give intervals containing zero in 99.6% of panels. Bounds concern the finite complete answers, not sampling confidence.

Randomly selecting half the missing trials gives approximately 594 requested observations per panel. A centered inverse-probability estimator uses .5 plus weighted deviation from .5. Under exact unchanged recovery it estimates −8.88 points. If only 40% of errors and 90% of correct answers return while the analyst assumes 80% overall, the estimate is −4.84 points. This thought experiment combines missing types. A real follow-up requires separate consent, cannot override refusal, and may change memory. Preserve unsure as a substantive category, allow withdrawal, separate missed visits and never assume access to nonresponders.

## Evidence refresh

Focused methods review, without systematic screening or journal quartile verification.

- [CHI 2026 AI Memory Gap](https://arxiv.org/abs/2509.11851) and [Park et al., preprint](https://arxiv.org/abs/2612.36315) motivate separate task stages and process records.
- [Journal of Mathematical Psychology 2026](https://doi.org/10.1016/j.jmp.2026.103015) motivates trait-specific recovery checks. Their working-memory parameters are not transferred.
- [Robust cognitive inference](https://pubmed.ncbi.nlm.nih.gov/41587193/) motivates deliberate contamination. Here we use ridge, not Bayesian posterior inference.
- [Limits of behavioral simulation](https://www.ifo.de/en/cesifo/publications/2026/working-paper/limits-behavioral-simulation-ai) motivates separating simulation stress tests from human predictions.
- [Westfall et al.](https://pubmed.ncbi.nlm.nih.gov/25111580/) motivate shared stimulus variation. [Double sampling](https://doi.org/10.1093/biomtc/ujaf038) motivates partial follow-up. Our target differs from their quantile estimand.

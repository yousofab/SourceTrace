# Phase 2 • A shift in reporting can resemble a loss of source memory

21 December 2026 | Aggregate reconstruction and independent methods check. Primary participant-level replication remains open.

## Access and literature update

The authors' [OSF entry](https://osf.io/dvkj9/) links to [Bayreuth study data and scripts](https://git.inf.uni-bayreuth.de/hci-ai/the-ai-memory-gap/ai-memory-gap-evaluation). OSF showed No License and a distractor file. The linked Git server returned a browser connection error. No validated mirror surfaced in search. We cannot infer that the repository is private or unavailable globally. Its license, commit, file schema, participant pairing, missingness and code remain unverified. No CHI participant was analyzed. No raw text or individual records belong in this repository.

The focused update searched for dvkj9, ai-memory-gap-evaluation, replication and mirrors, multidimensional source dependence, response selection, source guessing and metamemory interventions. It supplements the initial scoping review. Three studies changed the plan.

- [Ford & Nieznański](https://doi.org/10.3758/s13423-025-02702-9) model retrieval of two source attributes jointly. Their hierarchical approach addresses heterogeneity. Their primary Remember analysis differs from the auxiliary combined-response check below.
- [Schütz & Bröder](https://pubmed.ncbi.nlm.nih.gov/21310688/) show why source ROC evidence alone cannot settle threshold versus continuous models. Selection into recognition must be modeled.
- [Targeted metamemory control, 2026](https://doi.org/10.1007/s11409-026-09505-w) distinguishes correcting beliefs from directing study. This motivates separating the message from attention allocation. The task was schema-based memory, not AI writing.

## Reconstruction from Zindulka et al.

[CHI 2026, Sections 3–4, Tables 2–4](https://doi.org/10.1145/3772318.3791494). H denotes noAI and A withAI, not exclusive authorship. Read Table 3 by holding actual elaboration constant. Hit Ht = P(report AI idea | AI idea), F = P(report AI idea | noAI idea). These are among recognized targets under compatible model-based predictions. F is unrelated to recognizing a foil. For Table 4 reverse the roles. The two context rows compare like questions. The original 37.7 vs 64 comparison changes both the stage context and which answer is correct.

| Actual elaboration | Ht | F | Balanced accuracy | d′ | c |
|---|---:|---:|---:|---:|---:|
| noAI | .377 | .076 | .6505 | 1.119 | .873 |
| withAI | .793 | .360 | .7165 | 1.175 | −.229 |

Equal-variance Gaussian coordinates are d′ = z(Ht) − z(F), c = −[z(Ht)+z(F)]/2. For a conditional threshold model with perfect recovery s and otherwise an AI guess with probability g, s = Ht − F and g = F/(1−s). This gives s=.301 versus .433 and g=.109 versus .635. This simplified reparameterization differs from the authors’ pooled MPT. Both descriptions reproduce their inputs by construction.

Under all 16 corners of the reported marginal interval rectangle, Δc spans −1.293 to −.912 and Δd′ spans −.325 to .438. These are endpoint stresses without sampling covariance. They support neither a significance test nor equivalence. Equal discrimination can coexist with different balanced accuracy. Model-predicted probabilities do not estimate individual d′.

### Three constructive alternatives

1. Set common d′ to the arithmetic mean 1.14723 while retaining each c. The largest of four absolute residuals is 0.535 percentage points. This descriptive approximation has no held-out observations.
2. Fix evidence distributions across contexts to N(0,1) and N(μ,σ²). At threshold t, F=Φ(−t), Ht=Φ((μ−t)/σ). With two distinct ROC points, σ=Δz(F)/Δz(Ht) and μ=σz(Ht)−z(F). Here μ=1.1347 and σ=.9503. Two thresholds plus two distribution parameters saturate the four inputs. An exact match shows non-identification. It supplies no evidence for model superiority or a causal role of wording.
3. In a threshold account, hold s at its average and allow guessing to differ, centering both errors per context. The largest residual is 3.3 points. Allow s to vary and the residual is zero. Comparing raw residuals across these constructions is not model selection.

### Reporting check

Assume a single treatment-coded fixed-effects logit with HH baseline and response predictions obtained by direct inversion. Compare each main contrast and difference of differences to the printed coefficients. Expand each probability by ±.0005 and each coefficient by ±.005. All three Table 4 contrasts overlap. All three in each of Tables 2 and 3 fail under those assumptions. Back-solving HH separately from AH, HA and AA yields 98.33–98.35% for Table 2 and 92.73–92.78% for Table 3 versus printed 97.6% and 92.4%. Table 4 yields about 91.5%. Check coding, marginalization, averaging and manuscript versions before attributing a reporting error. Retain all printed inputs. Do not mix the observed target recognition rate 86.9% with conditional predictions.

### Phase 1 audit

Exhaustive integer enumeration validates the joint bounds on all four displayed pairs. They constrain recognized-only responses, conditional on coherence of two models. The 5.3-point lower bound is neither an intervention effect nor a sample-size input. The planning formula covers only a paired risk difference. The 197 invitations scenario does not power the new interaction or model discrimination. In the CHI paper 58.2% mentioned stylistic cues. This is self-report, not mediation evidence.

## Independent check on real data

[Ford & Nieznański, OSF Raw_Data_R_K.xlsx](https://osf.io/ucs34/). Read all 82 × 25 numeric cells in the public worksheet preview by row and column, retaining aggregate counts only. No workbook download completed. The separate Remember-only preview was incomplete and excluded. No indexing from the second sheet was applied. Source labels remain coded. No assumed translation of A/B into AI or human. The authors report a veracity presentation issue for two pairs and retain them. This is an exploratory descriptive reanalysis of combined responses, not a replication of their latent parameters.

Observed 4,427 responses versus 4,428 nominal. One AA block had eight rather than nine responses. Do not impute. Foils 1,476 with 1,453 correct rejections. Targets 2,951, recognized 2,565, joint correct 1,335. Joint accuracy conditional on recognition was 52.05% rounded (1,335/2,565), versus 45.24% across targets (1,335/2,951). These denominators illustrate selection, not an intervention effect.

For each truth code and person, let n be recognized items, g both correct, a and b each dimension correct. Pooled covariance is G/N − AB/N² where capitals sum persons. Within-person covariance is Σ(ng−ab)/Σn(n−1), weighting by eligible ordered pairs. It is descriptive, can reflect item composition or guessing and does not isolate a latent mechanism. A toy test produces pooled .25 and within 0 from two constant responders.

| Code | Within covariance | Exploratory 95% participant bootstrap |
|---|---:|---:|
| BA | .03590 | .02170 to .05068 |
| BB | −.04050 | −.05668 to −.02512 |
| AB | .03925 | .02292 to .05580 |
| AA | .01068 | −.00430 to .02622 |

Rows resampled intact 5,000 times with replacement, in original order for the sampling frame. Seed 332, LCG constants in benchmark.py. Order statistics 126 and 4,875. No multiplicity correction or stimulus resampling. Point estimates and intervals were calculated in the worksheet session. The default script replays recorded intervals and recalculates pooled values. The optional workbook path recomputes intervals and checks them, untested against downloaded bytes. Heterogeneous signs motivate allowing workflow-specific dependence and testing within-person structure. These data do not estimate AI effects.

## Next discriminating test

Hold original assistance, encoding actions and lag balanced. After common old/new recognition randomize retrieval display. Independently vary response incentives in at least three counterbalanced blocks without changing true prevalence. Include both true sources under each display and incentive. Estimate the joint old/new and paired response distribution with writer and prompt effects. Model confidence separately, since a confidence rating need not act like an experimentally moved criterion.

Compare invariant evidence with moving criteria against evidence changes and a hierarchical threshold model. Require held-out prediction on a third operating point, unseen writers and prompts. Include a display-neutral control and unexposed readers. A failure of invariance can reflect unequal cue diagnosticity or selection. Prespecify model recovery, expected precision, multiple testing and ethics before collection. If the incentive fails to move response rates, the experiment is inconclusive. Keep adaptive reminders deferred.

# Phase 11 | Is the winning model adequate?

[Persian report](REPORT.fa.md) · [Offline rehearsal](index.html) · [Stress test](stress.csv) · [Conditional planning](planning.csv)

Synthetic design study, 29 December 2026. No human observations, recruitment target or diagnostic use. This extends the observer task, not the co-writing experiment. Download raw HTML and open locally. Rehearsal bypasses delays. Keep checkpoints private and use fictitious IDs. They contain keys, use a local clock and are not tamper-proof. No server, submission endpoint or human-data estimator. The simulator models complete binary responses. Real unsure, decline and dropout need a separate analysis plan.

## Identification argument

Let p and q be trial vectors of yes probabilities under drafting and guess dependence. A person using probability w of independently redrawing the drafting strategy on each trial produces exactly the same binary response law as a person responding directly at wp+(1-w)q. Even unlimited independent binary observations cannot distinguish these two interpretations. A population with fraction w of persistent drafting users also gives that same marginal probability. Conditional on fixed nuisance values and independent response noise, persistent classes introduce cross-trial covariance w(1-w)(p_i-q_i)(p_j-q_j). This is why person linkage matters. Correlated item errors, learning or continuous random slopes could mimic persistence. The analysis cannot uniquely identify a psychological process.

## Design

64 cyclic lists, 48 distinct fictional episodes per list from p6, 12 per visit at 0/24/72/168 h. Every item appears once per block-by-cell across lists. Within visit, 8 crossed cued cells plus all 4 idea-by-draft controls. App and CSV use 0/1 and guess -1 for absent. Simulation recodes no/yes as -1/+1 and absent as zero. Each visit is shuffled separately. Assign list uniformly across the sample in a future pilot. This is a within-person absence manipulation. Carryover and compliance remain possible. A separate never-cued arm would address carryover. Comparing the nested 32 to 48 uses 50% more trials and ignores any added fatigue.

## Stress test and improvement

See audit.py. Use Y in {-1,1}. Conditional expectation is a R I - b + g(1-R)[w E+(1-w)J]. Here I, E, J denote idea, draft, guess and R is the p10 endpoint-matched curve. Per panel sample independent uniforms a [.44,.66], endpoint [.24,.66], g [.15,.41], b [-.06,.06]. Exponential or power equiprobably with log-uniform power timescale 1–72 h. Person-specific independent uniform offsets have half-widths .07, .10, .05, .04 respectively. No shared item effects here. Compare eight fixed proportions, persistent Bernoulli classes, an omitted .24(1-R)EJ interaction, and an omitted .16 I increment on uncued trials only (8 percentage points in accuracy). The last two effects are deliberately visible to the chosen checks, not a random sample of unknown models.

- For the same panel use p10 grid posterior on cued cells, summing over curves by mechanism label. high10 counts maximum mechanism mass at least .90. topD/C/R/M are winners before abstention. High selection outside the family measures unsupported specificity, not a proven mechanistic error.
- Start with absolute studentized across-person means of within-person sums weighted by EJ and IEJ. Add I(1-1.5 times cue presence) to detect changes in idea sensitivity. Finally add a one-sided dependence score. For each delayed trial multiply Y by E-J and subtract that trial's across-person mean. Per person take squared sum minus sum of squares. Studentize its mean. Use simulation calibration, not analytic t probabilities.
- For each N use 1,200 independent calibration panels with shared w in {0,.5,1} equally. For each nested check take rank ceil(.95 times 1201) of its maximum statistic. Flag strictly above. Fresh simulations use independent seeds. flag counts all alerts, high_after counts surviving high selections. Calibration is marginal under this reference mix, with no uniform 5% guarantee. Checks reuse responses for selection and criticism. This is not a formal split predictive check. At N=128, stable-class alerts rose from 23 to 90 of 400 after including dependence. For the unperturbed equal blend, 29/400 were flagged. The interaction alone was detected slightly better by the smaller test. Retain all ablations.
- On delayed cued responses estimate D and J slopes by orthogonal projections. If their sum exceeds .04, report D/(D+J) clipped to [0,1]. This heuristic threshold limits unstable division. MAE conditions on passing. At N=128 and w=.37, 368/400 passed with MAE .092. A surviving posterior winner is not proof of fit.

## Latent-class planning benchmark

Separate optimistic experiment. Fix a=.55, endpoint=.45, b=0, power timescale 6 and known g=.18 or .36. Equal prior for shared vs persistent and discrete uniform w from 0 to 1 in steps .02. Integrate the Bernoulli strategy once per trial vs once per participant, then integrate w across the panel. This two-level model learns population weight with latent person classes under persistence. No estimated nuisance distribution. Evaluate 25/50/75% (two off grid), both generators, four sizes and 400 independent panels per cell. Report high_correct and high_wrong at .90, marginal posterior mean weight MAE, equal-tail interval coverage count and pointwise 95% Wilson lower bound on high_correct rate. Exploratory planning criterion after inspection is minimum lower bound >=.80 across six cells for fixed gain. No simultaneous coverage or prespecified power claim. Only 512 at strong gain passed. Weak gain failed even there. Estimate effects, retention, order, attrition and item variance before powering human research.

## Evidence informing decisions

- [Li and Huggins, split predictive checks, JASA 2026](https://doi.org/10.1080/01621459.2026.2649585) motivates separating generalization assessment from relative ranking. Here calibration and evaluation panels are split, not subjects within a panel.
- [Wehenkel et al., ICML 2025](https://proceedings.mlr.press/v267/wehenkel25a.html) addresses simulator misspecification with real observations. Our simulations have no real anchor and cannot claim that calibration.
- [Hidden cognitive strategies](https://pmc.ncbi.nlm.nih.gov/articles/PMC10439044/) motivates checking strategy heterogeneity. We compare only two idealized structures.
- [Model recovery in metacognition](https://pmc.ncbi.nlm.nih.gov/articles/PMC10922729/) motivates recovering both rival generators before interpretation.
- [False memories without explicit misinformation](https://www.nature.com/articles/s41598-022-11749-w) cautions against equating cue absence with absence of social influence.

## Reproduction

From root run `sh p11/run.sh` with Python 3.12, NumPy 2.3.5, SciPy 1.17.0, Node and Pandoc. Seed 29122026, separate streams per size and experiment. 4,800 calibration + 17,600 stress evaluation + 19,200 planning panels. Monte Carlo SE for one 400-panel rate is at most 2.5 percentage points conditional on cutoffs. Comparisons across checks within row are paired. Tests compare all 3,072 allocations, both language flows in a mock DOM, label permutations, and likelihoods against exhaustive enumeration. An early development reshape mixed model labels. It was replaced by named marginalization before regenerating all reported results. Phase 10 source unchanged. No graphical browser or human usability validation.

# SourceTrace 05 | Can style mimic a source switch?

26 December 2026 · [فارسی](REPORT.fa.md) · [Pilot changes](protocol.md)

**Decision.** Test cue leakage before choosing a sample size. Keep the Phase 3 discrimination interaction primary. This exploratory module models only the binary idea report on fully probed targets. It supplements the Phase 4 joint model. No data on human AI co-writing were used to fit these simulations.

## Evidence audit

Targeted searches revisited delayed AI attribution, ownership by writing stage, source guessing, identifiability and text heuristics. This is a focused review without systematic coverage or journal quartile screening.

- [Zindulka et al., CHI 2026](https://arxiv.org/abs/2509.11851) motivates delayed attribution. Both [OSF](https://osf.io/dvkj9/) and the [evaluation repository](https://git.inf.uni-bayreuth.de/hci-ai/the-ai-memory-gap/ai-memory-gap-evaluation) failed retrieval again. [Issue 1](https://github.com/yousofab/SourceTrace/issues/1) remains open.
- [Gero et al., 2026 preprint](https://arxiv.org/abs/2604.11009) varies support stage and measures ownership. A response shift here cannot establish ownership. [Jakesch et al.](https://arxiv.org/abs/2206.07271) motivate testing linguistic heuristics in a different setting. Neither supplies our cue coefficients.
- [Hierarchical source MPTs](https://doi.org/10.3758/s13428-024-02370-y) distinguish guesses from recovery. [Hahn & Wang, 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13578815/) motivate testing identifiability before interpreting estimates. Our restricted method uses moments with writer-level uncertainty, without a Bayesian prior or individual diagnosis.
- [Schaper et al., Table 1](https://doi.org/10.3758/s13421-025-01757-2) checked against the [university PDF](https://docserv.uni-duesseldorf.de/servlets/DerivateServlet/Derivate-78687/schaper_manipulating.pdf). All 36 counts match [input](../p4/external.csv). No raw records or trial linkage.

## Empirical diagnostic

Among recognized targets let h and g denote expected-source report rates given expected and unexpected truth. Symmetric perfect retrieval with probability s and otherwise a common expected guess q implies h=s+(1-s)q and g=(1-s)q. Thus s=h−g and q=g/(1−s). Among false alarms, the expected response proportion exceeds q by 9.10–15.60 percentage points across four arms ([results](benchmark.csv)). This descriptive discrepancy challenges using foils as direct guess calibration. Retrieval asymmetry, selection and aggregation are alternatives. No participant-level test or replication of the original MPT. These experiments concern schemas, without AI.

## Restricted generative model

I and E encode actual assistance at idea and elaboration stages (+1 AI, −1 unaided). Y is the reported idea sign. With probability 1−d−c report I, with c report E, otherwise guess AI with probability (1−b/d)/2. Require d>0, c≥0, d+c≤1 and |b|≤d. Then

    mean(Y) = (1−d−c) I + c E − b

D,C,B are late minus early changes in d,c,b. D is loss of diagnostic responding under this model, C is reliance on elaboration, B is net unaided response tilt. B combines guess rate and preference. No literal neural decay, subjective ownership or unique psychological route follows. In balanced cells the change in mean Y times E gives C, the negative change in mean Y times (I+E) gives D, and the negative change in mean Y gives B. A .09 B shift reduces AI reports by 4.5 percentage points. A .09 C shift moves discordant reports by 9 points. Magnitudes are not comparable behavioral effects.

[Rank](rank.csv) of the baseline and change design is 6/6, falling to 3/6 at delay alone and 4/6 with only matched or only discordant items. Adding a free delayed style term aE yields rank 6/7. Exact equivalence holds for (D,C,B,a)=(.09,0,0,.09) and (0,.09,0,0). In general the fitted values become D−a and C+a. Extra writers cannot resolve the alias. This proof assumes the binary report law, without further measurements.

## Recovery and failure

Run **sh p5/run.sh** from the repo root, Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. No network. [Code](recovery.py) uses 48 distinct items per writer, three per time × idea × elaboration × display cell. Independent uniform deviations across writers surround early (.44,.08,.02) with half widths (.08,.03,.06) and changes with half widths (.045,.02,.04). No shared prompt effects, missing reports, refusal or attrition. Random seeds 522600+k in loop order. Outcomes are conditional on this hypothetical world.

[Recovery](recovery.csv) includes 48 base and two stress scenarios, 1,000 panels each. Each of three two-sided writer t tests uses .05/3. Last eight columns give detection sets regardless of sign. Null means no detection. Signed exact also requires positive active estimates. This is operational recovery by simultaneous contrasts, not posterior model probabilities. [Parameter errors](parameters.csv) use all panels before selection. At 128 writers and .09, signed exact for D/C/B separately is 66.7/91.2/90.3%, falling to 56.7% together. At .04 together it is 0/1000. At .09 null, 3.8% flag anything. Monte Carlo SE per proportion ≤1.59 percentage points. No confirmatory power claim.

With D=.09 and a=.09, C alone is flagged 91.8%. An auxiliary .05 display interaction flags only 5.5% if both displays leak equally, versus 97.8% when only final leaks at .18. A negative interaction test cannot clear the stimuli.

[Countermeasure](cue.py) replaces aE by .09J+rE at delay. Independently assigned style sign J has one of each sign and a third fair draw per cell. The paired difference divided by two estimates cue strength. Separate two-sided .05 diagnostic with positive estimate. [9,000 further panels](cue.csv) use seeds 81000+10n+k. At 128 writers and r=0, C alone falls to 0.7%, any C to 2.3%, D alone positive reaches 67.7%. With r=.06, C alone rises from 56.1% to 78.5% as n rises from 128 to 256. Changing the data-generating process presumes successful control of style, which is unverified. A randomized added cue alone cannot remove residual leakage.

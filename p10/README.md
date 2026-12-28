# SourceTrace 10 · When do competing accounts disagree?

28 December 2026 · [Practice app](index.html) · [Persian report](REPORT.fa.md) · [All Persian reports](../p9/Reports.fa.html)

**Decision.** Rehearse immediate, 24, 72 and 168 hours. It is an operational compromise with day-aligned visits. The best average screen instead selected 18 and 36 hours, while the best worst-case screen selected 48 and 72. Small differences between schedules do not establish superiority. Keep [Phase 9](../p9/README.md) as the distinct co-writing experiment. Do not recruit from this prototype.

## Stimulus logic

Take a fictional writer who organized returned books. At study, assign separate statuses for idea help I and drafting help E. At retrieval, present a random guess J about the idea source. It is explicitly described as uninformative. Report idea help Y. Each factor is +1 for AI assistance and −1 for no assistance in the model (1/0 in the app and allocation CSV). None is a claim about the actual origin of the item. These are observer-memory stimuli. A J effect could be suggestion compliance, demand or response bias. Calling it internal memory reconstruction would require further controls, including absent cues. The temporal test also cannot distinguish decay from interference or rehearsal.

The [bank](../p6/items.tsv) has 64 topics/items across eight domains. Every list contains 32 distinct episodes with all eight I,E,J combinations once per block. Each block contains one item per domain. Within each list and domain each factor has two values of each sign across four blocks. Across all 64 lists every item occupies every block × combination once. [Allocation](allocation.csv) is fixed. Presentation order is shuffled once and saved. Do not disclose quotas. List knowledge and prior responses can still aid guessing.

[Predictions](predictions.csv) show diagnostic and control cases under illustrative parameters. At 168 h with I=−1,E=+1,J=−1, predicted yes rates for D,C,R are .37625,.45325,.29925. Switching J reverses the R tendency while leaving C unchanged. For E=J the two mechanisms agree exactly. With E and J always aligned the two model columns coincide, no matter how many writers are added. Orthogonal manipulation is what restores the contrast. This does not rule out unmodeled strategies.

## Retention and report models

Let t be elapsed hours and r the fraction of initial source sensitivity left at day seven.

    Exp: R(t) = r^(t/168)
    Pow: R(t) = r^[log(1+t/tau)/log(1+168/tau)]
    P(Y=1) = [1 + a R(t) I + g (1−R(t)) Z − b] / 2

D sets Z=0, C uses drafting status E, R uses random guess J, and the extension M uses (E+J)/2. Here a is initial source sensitivity, b a reporting offset and g a loading on the competing cue. Initial and day-seven values agree between curves by construction. The matched two-time design is a negative control using two independent sets of eight items per endpoint. It must give 50% curve recovery with equal priors and half-credit for ties. This property does not apply to all forgetting studies.

## Screening

[design.py](design.py) enumerates 120 pairs on a 16-point menu. Operational choices h1 ≥6, h2−h1 ≥18 and h2 ≤120 leave 51 pairs. Each of 24 possible power-law settings is compared against 1,833 re-fitted exponential competitors. Minimize average Bernoulli Jensen–Shannon divergence in bits over the four equally weighted times for each setting. Then maximize its mean or minimum over settings. This is a one-direction profile screen for decay alone. The local log determinant of binomial Fisher information for (a,r,log tau) is an additional diagnostic at (.55,.45,24), computed by central differences. [Screen](screen.csv) does not use actual participant behavior, financial costs or observed dropout.

## Recovery, failure and revision

[recover.py](recover.py) sums grouped binomial likelihoods over equal-weight parameter grids within equally weighted model families. The grids use a=.45,.55,.65, r=.25,.45,.65, g=.14,.28,.42 for active cues, b=−.06,0,.06 and power scales 1,6,24,72 h. A single parameter set is inferred per panel. Report joint model accuracy, marginal curve and mechanism accuracy separately. Ties split credit in screening. The first experiment comprises 88,000 synthetic panels. For each of five schedules use 400 panels per truth and condition. Generating parameters are continuous, with log-uniform power timescale. Stress includes 14% fair guessing and expected visit retention 100/90/80/70%. The slow case fixes power scale to 144 hours, outside the grid. Weak sets g=.075. Aliased forces J=E. Blend is not in the original candidate set. See [summary](summary.csv), [cell results](recovery.csv) and [confusion matrices](confusion.csv).

At N=128 the day-aligned schedule has 84.75% joint recovery under clean generation, 78.67% under stress, 58.00% for slow and 51.04% for weak. The 87% clean curve result falls to 59.88% for slow. The small gap from other four-time designs should not drive recruitment. There is no sample-size recommendation.

[holdout.py](holdout.py) generates 5,760 new panels across three schedules, eight truths and 240 panels each. Every panel has 128 synthetic observers, twice through the exact 64-list bank. Initial sensitivity, retention, loading and tilt vary by person. Shared item offsets are uniform ±.05. Both inference engines receive identical outcomes. The pooled binomial fits ignore this dependence, so posterior thresholds are decision rules, not calibrated posterior guarantees. Independent panel seeds do not constitute external validation.

In day-aligned mixed panels the original six families cannot select a mixed truth. At posterior mechanism probability ≥.90 they make 267/480 confident errors. Adding two matched mixture families reduces this to 8/480, with 307/480 confident correct and 165/480 undecided. Top-choice mixed recovery is 439/480. In pure panels top-choice mechanism recovery falls from 97.4% to 94.6%. This trade-off and the exactly matched 50:50 mixture matter. The held-out simulation tests parameter heterogeneity, not arbitrary mixing proportions. See [results](holdout.csv).

## Use and verification

Download raw index.html and open offline. Choose language, list and schedule. The default bypasses delays for rehearsal. Time-gated mode uses elapsed time from encoding end on the local device, allows late entry and logs actual elapsed hours. Each item appears in one test only. Save a private checkpoint after each visit. It contains answer keys. The break at zero hours in the endpoint control is intentional. Refusal and uncertainty remain distinct. The simulations assume binary outcomes and scheduled times. Never feed unreviewed human exports into this recovery benchmark.

Run sh p10/run.sh with Python 3.12, NumPy 2.3.5, SciPy 1.17, Node 24, fontTools and pandoc. The generated index.html is standalone. app.html is a source template. Tests compare all 2,048 schedule rows to JavaScript, simulate both language flows on all schedules, check return gates and exports, and audit the character forms and fonts. A minimal DOM simulates page interactions. Graphical browser rendering was unavailable. No human data or CHI records were collected.

Persian typography was normalized at source, including prior forms and generators. The supplied B Nazanin weights remain embedded. The [archive](../p9/Reports.fa.html) covers stages 1–10. Rebuilding p6 and p7 changed subword-based scores slightly. Top-1 paired choices and the count of flagged items were unchanged. The earlier commit preserves original data. Markdown display fonts are controlled by the reader.

## Focused evidence refresh

- [Making models disagree to learn how brains compute, 2026](https://doi.org/10.1038/s41583-026-01070-0) and [Golan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7703564/) motivate selecting high-disagreement cases with matched low-disagreement controls. Our stimuli concern source attribution rather than visual classification.
- [Time-variant forgetting, 2026](https://doi.org/10.1038/s41539-026-00447-1) motivates sampling interior times. [Artifactual power curves](https://pubmed.ncbi.nlm.nih.gov/9337590/) motivates individual variation. Aggregate curve recovery is not individual mechanism identification.
- [Targeted metamemory control](https://doi.org/10.1007/s11409-026-09505-w) motivates caution about encoding strategies and expectancy.
- [Online simulator-based model selection](https://doi.org/10.1007/s42113-023-00180-7) motivates comparing model families rather than parameter precision alone.
- [The AI Memory Gap](https://arxiv.org/abs/2509.11851) motivates the two assistance stages. This controlled task is not a replication.

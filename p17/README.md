# SourceTrace 17 | When does a new foil identify a process?

[Persian report](REPORT.fa.md) · [Offline review task](index.html) · [Protocol and ERP notes](protocol.md) · [Design](design.csv) · [Stress](stress.csv) · [Validation](validation.csv)

Synthetic methods study, 30 December 2026. No human, EEG or clinical findings. This is a separate immediate three-source task. It does not retrofit the binary longitudinal data in phase 16. The construction in [phase 16](../p16/diagnostics.py) remains valid.

## Reproduce
Extract the complete kit. Open index.html in p17, use dummy responses and export only if desired. No site or installation is required for the walkthrough. Run these from p17 for replication (Python 3.12, NumPy 2.3.5, SciPy 1.17.0, Node 24 tested on Linux).

    python reproduce.py
    python review.py /absolute/path/to/private/dummy/files

The first command rebuilds the interface from p14, recomputes all tables in a temporary directory, runs tests and checks byte equality. Numerical libraries may differ across platforms. The second reads *.st17.json locally. Review treats every file as a separate exercise. Remove duplicates first. Never commit exports. Counts in rows 0–3 are correct-fast, correct-slow, wrong-fast, wrong-slow. Nonbinary, hidden or outside 150–10000 ms responses are omitted and counted. Conditional grid probabilities are shown only for 20+ walkthroughs per language with 60+ usable observations per arm. These thresholds are illustrative. No individual scoring. No pilot recruitment.

## A response-time multinomial processing tree
The standard contrast is original vs misleading alternative. The replacement contrasts original vs a third source never suggested for that item. Controls omit the cue and use a yoked alternative. Let r be probability of retrieval, m the fractional cue-related loss and s the probability of randomizing the report. With cue c and replacement f, both 0 or 1, set w = r(1−cm), p = cs(1−f+fL). L is carryover to the replacement. Mix diffusion kernels Q = w H + (1−w) G. P = (1−p)Q + p U(Q), where U randomizes the side with equal probability while retaining the RT bin. L=0 in the reference model. Report randomization is an assumption, not direct copying of advice.

Each branch has unit diffusion, symmetric bounds ±0.68, start 0, nondecision time 0.32 s and drift 1.7 for H or 0 for G. Probability of the correct boundary is logistic(2bv). Conditional exit time is independent of boundary by symmetry within branch. Fast means RT ≤ 850 ms. models.py integrates first exit via the survival series. check.py independently integrates upper-bound flux using images. This is a two-bin generative DDM with fixed kernels, not free continuous RT fitting. No timing parameter was estimated from humans.

### Conditional identification
Let A be excess accuracy above .5, K = logistic(2bv) − .5 for H. Controls give A0 = Kr. Standard cued gives AS = A0(1−m)(1−s). With L=0 replacement gives AF = A0(1−m). Thus r=A0/K, m=1−AF/A0 and s=1−AS/AF when denominators are positive and K is known. Standard choice alone identifies only a product. These equations assume equal baseline retrievability, fixed kernels and no report carryover. A nonzero unknown L breaks the inversion. [Numerical ranks](local.csv) use central differences at (.70,.26,.23,.35,.04) truncated to the parameter count, tolerance 1e−7. Design 2 uses standard arms only. Design 4 uses all. Local full rank does not guarantee practical estimation.

Counterexample: set L=1 and U(Q)=G, so the overwritten report imitates guessing in both side and latency. Then P = r(1−cm)(1−cs)H + [1−r(1−cm)(1−cs)]G. Loss-only, report-only and matched mixed hypotheses are exactly equal for every arm. None of the restricted classifiers includes that possibility. Always report this ambiguity.

## Design and validation
Prior model weights 1/4. Null has no change, loss has m=h, report has s=h, mixed has m=s=1−sqrt(1−h). Independent uniform grids r in {.45,.60,.75,.90}, h in {.18,.36,.54}. The null is repeated to preserve equal mass. A cohort shares one parameter vector. Bayesian model probabilities sum multinomial likelihoods over parameters in log space. No empirical priors or item-level estimates.

audit.py uses seed 1701, 12000 prior draws per design and size, stratified over 48 rows. Expected information is mean log2 posterior/prior on the generating model. MCSE is the unstratified plug-in estimate. Metrics use the same draw within design. Argmax accuracy breaks ties by first index and is secondary. Compare five fixed allocations with equal control counts. The highest estimated joint information among interior allocations at 20 sessions selects 12 replacement trials. The raw utility is scenario dependent. [Single-trial bits](information.csv) marginalize nuisance parameters separately. A control alone provides zero model bits but informs r jointly. Individual story rankings cannot be inferred under item exchangeability.

Stress test seed 1702 crosses 5 conditions, 4 generators, 3 sizes and 1000 replicates. Off-grid uses r=.68,h=.27. Leak uses L=.60. Delay adds 90 ms for cued tests. Alias uses the counterexample. robust.py seed 1703 uses 1000 new cohorts per generator and condition at 80 sessions. Adjusted averages L in {0,.30,.60} and delays {0,45,90} ms independently inside each model. Combined tests L=.45 and 65 ms. Subject variation uses two equal-sized subgroups at r±.08. All validation generators still use the fixed within-branch drift assumptions. This is a fresh simulation, not external validation.

Threshold .90 with abstention. Guard requires adjusted and choice-only decisions to agree above threshold (in stress.csv it uses the original joint model). Decisions are paired over the same cohort, not additional replications. Wrong counts use all cohorts as denominator. Under full mimicry any forced interpretation is unwarranted. Examine abstention and sensitivity alongside errors.

## Targeted evidence review
[1] [McCloskey & Zaragoza, 1985](https://pubmed.ncbi.nlm.nih.gov/3156942/) motivate removing the suggested option. Our distractor is new for that item, not an unfamiliar category.
[2] [TreeBUGS](https://doi.org/10.3758/s13428-017-0869-7) motivates modeling heterogeneity. Current grid pooling is simpler.
[3] [RT-MPTs with diffusion kernels](https://www.sciencedirect.com/science/article/pii/S0022249624000270) motivates the joint kernel. The present two-bin construction is independent code.
[4] [Cavagnaro et al.](https://pubmed.ncbi.nlm.nih.gov/20028226/) motivate information-based design. [Maximin robust design, 2026 preprint](https://arxiv.org/abs/2603.14094) motivates misspecification checks. We did not implement their maximin algorithm.
[5] [ERP meta-analysis](https://pubmed.ncbi.nlm.nih.gov/37434046/) and [2026 correction retrieval work](https://pubmed.ncbi.nlm.nih.gov/41812860/) motivate auxiliary timing measures. Neither validates a unique neural readout here.

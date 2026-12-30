# SourceTrace 18 | Can recognition EEG travel from words to objects?

30 December 2026 · [فارسی](REPORT.fa.md) · [Effects](effects.csv) · [Prediction](prediction.csv) · [Transfer](transfer.csv) · [QC](qc.csv) · [Artifact audit](audit.csv)

**Decision.** Keep a parietal window for a future independent localizer. The current evidence does not justify using EEG to adjudicate memory change versus report bias in [phase 17](../p17/protocol.md). These are exploratory secondary analyses of two public recognition studies. Neither includes the misleading AI cue or foil intervention. Remember (R) and Know (K) are subjective old-item reports. Neither provides ground truth for a latent process.

## Reproduce

From p18 with Python 3.12, curl with byte ranges, R (base 4.5 tested), internet and a fresh, dedicated cache outside your repository. Allow about 5 GB of downloads plus dependencies and at least 10 GB of RAM. Use a disposable spool. Verified downloaded EEG binaries in that spool are removed after extraction. Keep the trial cache private.

    python -m venv .venv
    . .venv/bin/activate
    python -m pip install -r requirements.txt
    export ST18_CACHE="$HOME/sourcetrace18-cache"
    export OPENBLAS_NUM_THREADS=1
    python reproduce.py

The pipeline checks the metadata and EEG object listing digest for the selected OpenNeuro inputs, each binary against its single-part ETag, and the OSF RData against SHA256. The public S3 endpoint can change. If the fingerprint differs, recover the cited snapshot before comparing results. Resume only from your own unchanged, trusted cache. A new cache is required after changing extraction. R reads the processed archive during initial extraction. The aggregate rerun from cached trials reproduced effects, prediction, QC and transfer CSVs byte for byte on the test system. The first run used separate extraction commands. No fresh network replay of the entire wrapper was performed.

## Data and measurement

1. Kulin A, Jahn KA, Canda A, Herzmann G. [Production effect EEG, OpenNeuro ds009147 v1.0.0](https://doi.org/10.18112/openneuro.ds009147.v1.0.0), CC0. Associated manuscript cited by the dataset, *Production modulates neural correlates of memory encoding but not retrieval: ERP subsequent-memory and remember/know evidence for the production effect*. Use all 28 analysis participants of 38 listed. Each studied 240 words aloud or silently and saw 360 probes including 120 new items. We matched 16,800 event codes to BrainVision markers within one sample. All 112 R/K counts by condition and participant matched the archived behavior. Key timestamps minus stimulus onset minus recorded RT were within 14 ms of 2 seconds. RT starts at the response prompt, so this is retrospective prediction.
2. Helbing, Draschkow & Võ (2025), [object recognition during search versus memorization](https://pubmed.ncbi.nlm.nih.gov/40706010/). [OpenNeuro ds005189](https://doi.org/10.18112/openneuro.ds005189.v1.0.2) · [analysis archive](https://osf.io/esr5q/). We used the processed [RData](https://osf.io/download/pk3sd/) only. Of 9,000 behavioral records from 30 people, 8,357 matched both windows by subject, task, trial, object type and response. Each matched window included 60 frontal or 120 parietal electrode-time observations. Original preprocessing and stimulus differences remain potential sources of shift.

MNE BrainVision reader, 31 recorded signals at 500 Hz, implicit Fp1 restored in the 32-channel average denominator. Padded epochs from −700 to 1500 ms, fourth-order Butterworth low-pass at 30 Hz forward and reverse, no high-pass or ICA. Reject peak-to-peak swings above 150 µV at any monitored site including Fp2 from −200 to 900 ms. ERP baseline −200 to 0 ms. Windows are half-open. 5,416 study and 8,735 test trials survived. The last 100 ms of the late study window lie outside the rejection interval. Archived means for the same people used 40 Hz, ocular ICA and ±100 µV rejection. Their correct rejections were split across nominal production labels, ours pooled. This cross-check shares participants.

| Window | Sites | First minus second | Estimate [95% interval] |
|---|---|---|---|
| Retrieval 300–500 ms | F3 Fz F4 | K hit vs correct rejection | 0.111 [−0.297, 0.509] µV |
| Retrieval 500–900 ms | P3 Pz P4 | R vs K hits | 0.916 [0.333, 1.460] µV |
| Study 300–500 ms | P3 Pz P4 | later R vs later miss | −0.014 [−0.597, 0.572] µV |
| Study 600–1000 ms | P3 Pz P4 | later R vs later miss | 0.016 [−0.598, 0.657] µV |
| Retrieval 100–900 ms | Fz FC1 FC2 | R vs K hits | 0.319 [0.103, 0.534] dB |

Theta is a coarse frontal power proxy. Detrend the spatial mean, Hann taper, pad 400 samples to 500, average squared Fourier magnitude at 4–7 Hz, then log-transform per trial. Evoked and aperiodic contributions remain. No claim about connectivity, sources or oscillatory specificity.

## Evidence and failure modes

Average over trials within each production condition, then weight conditions and participants equally. Two-sided one-sample t tests of person differences, Benjamini–Hochberg within each effects.csv processing family (five raw features or three archived). All other checks exploratory, uncorrected. Intervals use 10,000 percentile bootstrap draws over people with seed 1801. They condition on fitted out-of-fold predictions, ignoring shared training uncertainty. Use the paired intervals for gains. No pooled individual-trial inference or formal equivalence test.

* Archived parietal R−K was 0.519 µV [0.223, 0.820], r=0.628 with the reprocessing. Late encoding agreement was poor (r=−0.003), with as few as one retained miss in a cell. Avoid mechanistic interpretation. QC requires ≥10 observations per R/K by production cell. The 26 eligible people at 150 µV yielded 0.804 µV [0.205, 1.373]. The audit independently pivots the cells, tests 100,000 participant sign flips under symmetry, and restricts absolute baseline-corrected mean Fp2 at 300–900 ms. This proxy cannot eliminate ocular confounding.
* For 1,783 R and 2,156 K word hits, train standardization and L2 logistic regression (C=1) on 27 people, evaluate the remaining person, rotate. Behavior uses production, word length, position and log RT. Joint adds both retrieval ERPs and theta. In prediction.csv erp and theta denote additions to behavior. Controls add pre-onset differences or Fp2. Score is the raw metric. Mean is gain over behavior, positive for higher AUC or lower Brier/log loss in bits. Reference gains are zero by definition. Mean log-loss gain −0.00117 [−0.00737, 0.00487] bits, positive for 14/28. Neither changing rejection to 100 or 200 µV nor leaving out an entire recording software group established improvement.
* In transfer.csv only the two ERP features enter the decoder. AUC entries subtract 0.5. Word held-out AUC 0.549 [0.519, 0.580]. Fit once to all eligible word hits, apply unchanged to 2,386 object target hits (1,878 R, 508 K). AUC 0.521 [0.482, 0.560], 15/30 above chance. Equal weighting of eligible blocks per person yielded 0.522. Restricting to ≥10 R and K per person yielded 0.532 in 21 people. Adding distractors changes the estimand. No object labels used to fit, tune or calibrate. An object frontal K versus correct rejection contrast was positive despite the weak word contrast. Task and preprocessing differ, and this is not a formal interaction test.

## Why these constraints matter

The [recognition ERP meta-analysis](https://pubmed.ncbi.nlm.nih.gov/37434046/) and [2026 fluency experiment](https://pubmed.ncbi.nlm.nih.gov/42044583/) motivate separating contrasts and controlling fluency before assigning a process to FN400 or LPC. [Participant leakage in EEG decoding](https://doi.org/10.3389/fnins.2024.1373515) motivates subject splits. [Theta synchronization work](https://pmc.ncbi.nlm.nih.gov/articles/PMC12005240/) motivates distinguishing power from synchrony. This targeted review is exploratory and does not pool published effect sizes.

Next, preregister a hardware-synchronized source experiment with an independent recognition localizer, matched unseen items, randomized cue by replacement, motor counterbalancing and a label-free context probe. Compare models on held-out people with behavior and RT fixed as baseline. Require an independently replicated gain and distinct model predictions for context before claiming identification. Estimate cell precision and trial burden in a pilot first. The six probes per arm in the phase 17 walkthrough are insufficient evidence of feasibility.

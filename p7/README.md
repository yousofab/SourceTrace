# SourceTrace 07 · Does the schedule reveal assistance?

28 December 2026 · [فارسی](REPORT.fa.md) · [Download raw HTML](index.html) · [Design audit](residual.csv) · [Translation controls](controls.csv)

## Decision

Use the 32-target version for **rehearsal**. Preserve v6 for comparison. The primary outcome of the proposed study remains source discrimination. There are no participant estimates here. Assignment to an offer (I for idea, E for elaboration), reported uptake, recalled use and ownership are distinct variables.

The v6 wording-order classifier was aimed at the manipulation J, not the offers. In v7 it still recognizes J on 100% of full sentences in held-out topics. That makes template learning plausible. A different test uncovered a real allocation problem.

## Design inspection

For each list group targets by observable cues. For each group take the number in its largest label category, sum, then divide by the number of targets. This is the best **lookup with access to that list's frequencies**, not cross-validated human prediction. F is display format, T delay, J goal/action order, Q source-question order, K template family in v7. For target versus foil use equal class weights, since class sizes differ. Each row below uses F,T,J,Q,topic and K where applicable. These are averages over the finite lists. Tiny v6 strata make the lookup optimistic.

| schedule | I | E | I=E | exact pair | target vs foil balanced |
|---|---:|---:|---:|---:|---:|
| v6, 48 targets | .964 | .912 | .925 | .898 | .939 |
| rejected 48-target revision | .500 | .500 | 1 | .500 | .750 |
| v7, 32 targets | .500 | .500 | .500 | .250 | .500 |

[Two-cue analysis](leakage.csv) uses J and Q without topic. For each list hold out one of eight topics, fit whether J XOR Q or its complement predicts I more often on the other seven, score ties as half credit, and pool held-out predictions. V6 yields 40/48 on each list. V7 yields 16/32 in expectation under tie breaking. This transfer test assumes access to the other topics' assigned labels. It was designed after inspecting v6. No independent confirmation is claimed. [Style scores](style.csv) use the v6 character TF–IDF logistic method, fitting separately in each fold. These are template controls.

**Construction.** Per list each topic has one fixed display, time, cue order, question order and template family. Four different targets cover all I × E combinations once, alongside one foil in that same stratum. Each list has two targets in each I × E × F × T cell. Every item appears in 128 target slots across 256 lists, twice in each I × E × F × T × J × Q combination, plus 32 foil slots. Each session has 16 targets and four foils. Rotate lists separately by language. In each eight-item topic three items are reserved per list. The code targets balance on these features only.

**Costs.** Topic and presentation conditions now coincide within writer. Delay comparisons require rotation across writers and modelling prompt and writer dependence. The slot budget dropped from 48 to 32 targets and from 16 to eight foils. Reassess precision, recognition false alarms and carryover before recruitment. Exact quotas may aid inference from earlier responses. No guarantee covers item identity, semantic content, sequential position, actual uptake, missed sessions or selective refusal. Do not reuse Phase 4 planning rates. Do not interpret the Phase 5 model as identified by this experiment. Standardized cards can differ from drafts.

## Bilingual checks

The same [64 source rows](../p6/items.tsv) generate three variants per F × J in each language, 1,536 possible displays. These include punctuation variants for fragments. They are dependent transformations. Tests check exact goal and action retention, ordering and uniqueness. No live model or paid service is invoked.

[align.py](align.py) learns a local subword mapping. Fit separate character TF–IDF spaces (2–4 grams) and a dual ridge map with penalty 1 on 168 goal/action/hint pairs from seven topics. Test the eighth, rotating all topics. For each action or hint, choose its translation over the other proposal for the same goal. One tie earns half. There are 128 choices per direction. The alternatives are hard topic controls, not guaranteed minimal pairs. The correct matches are the bank's own links.

| direction | original | within-item training swaps | fully permuted training |
|---|---:|---:|---:|
| English to Persian | 113/128 | 76.56% | 50.66% |
| Persian to English | 112/128 | 75.90% | 50.71% |

[controls.py](controls.py) runs 500 training perturbations per control, preserving evaluation alignment. Within-item swaps randomly exchange action and hint for each training item with probability .5 and keep goals intact. Full permutations break all training pairings. The CSV quantiles describe randomization spread, not participant confidence intervals. Residual high accuracy under partial swaps suggests shared vocabulary or structure is helpful. A local linear representation cannot certify semantic equivalence. Neural snapshots were unavailable. No claim of running the optional v6 neural script.

### Human review packet

Assign one of [A](formA.csv), [B](formB.csv), [C](formC.csv), [D](formD.csv) per independent bilingual reviewer, privately, keeping [key](key.csv) and [priority items](review_queue.csv) separate. Each form contains one judgment per topic item and 32 deliberate mismatches. Rate whether the proposed actions convey the same proposition (1/0), rate Persian fluency from 1 poor to 5 natural, and note additions or ambiguity. Leave uncertain matches blank. Use multiple independent ratings before adjudication. Check all rows including the 20 priority items, plus goal translations and sentence naturalness separately. The key captures intended matches only. These materials have not been administered.

## Rehearsal and reproduction

Download raw index.html, open locally and leave demo on for a quick check. For a full run disable demo and select a list from 0 to 255. Use disposable codes. Keep checkpoint and result files private. They contain plaintext and assignments. Resume v7 only, after 168 hours from writing completion, using the device clock. A partial trial restarts. See [v6 precautions](../p6/README.md). Run python p7/summarize.py with the local result path for descriptive counts.

Run `sh p7/run.sh` from repository root with Python 3.12, NumPy 2.3.5, scikit-learn 1.8 and Node 24. [candidate.js](candidate.js) is a rejected schedule used only in tests. Two full runs matched byte for byte. Simulated DOM tests cover both languages, writing, checkpoint, early return rejection, artificial clock advance, completion, reader and demo. The actual Chromium binary and neural weights were unavailable. Check real rendering, download and resume before field use. No new CHI records, human validation, ethics clearance or preregistration.

## Research refresh

Targeted search on bilingual contrast sets, source attribution and experimental controls. No systematic or quartile screening.

- [ALEE, EMNLP 2026](https://aclanthology.org/2026.emnlp-main.63/) motivates close cross-language alternatives. We do not replicate its AMR method.
- [FaMTEB, Findings 2025](https://aclanthology.org/2025.findings-emnlp.614/) motivates task-specific Persian evaluation.
- [Park et al., 2026 preprint](https://arxiv.org/abs/2612.36315) motivates keeping process evidence separate from retrospective judgments.
- [Stimulus validation, Behavior Research Methods 2026](https://pubmed.ncbi.nlm.nih.gov/41975119/) informs the independent validation plan.
- [Brooks, 2012](https://pubmed.ncbi.nlm.nih.gov/22799624/) motivates future serial-order checks beyond static balance.
- [Counterfactual test-time augmentation, 2026 preprint](https://arxiv.org/abs/2610.33904) motivates probing shortcuts directly. We intervene on assignment rather than model inference.

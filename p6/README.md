# SourceTrace 06 · Bilingual stimulus feasibility lab

26 December 2026 · [فارسی](REPORT.fa.md) · [Standalone file](index.html) · [Editable bank](items.tsv) · [Audit](audit.csv)

## Run offline

Download the raw index.html file and open it locally in a modern browser. No build, remote service, storage API or model key is needed. Use a disposable alphanumeric code, list 0–127, select language and acknowledge local recording. Start with the short demo. Disable the demo only for a complete rehearsal. To run the reader task use a fresh session with a person who has never seen the materials. Use one language per participant. Do not recruit on this draft.

The writer completes 48 two-step trials and two tests of 24 old goals and eight new goals each. The second test opens 168 hours after writing ends according to the device clock. At the end of the first test **download the checkpoint**. Reopen this same version and load that file to return. Final export is JSON. A checkpoint preserves completed trials only. Interrupting a trial repeats that trial and its cues. Record interruptions separately and exclude affected trials in a validation study. There is no background save, automatic reminder, access control, time enforcement against clock edits or tamper resistance. Treat all files as sensitive, plaintext, unverified local data. The checkpoint contains assignments and text. Keep it under researcher control. Never upload participant files to this repository. Open only your own checkpoints.

## What this tests

Each row holds a common goal, one candidate action and a distinct prewritten AI idea suggestion in English and Persian. The drafting offer is a common sentence scaffold. No live LLM is used. Writers may decline an offer, propose something else or skip. The source question refers to using the supplied suggestion. An unoffered suggestion is coded unused by design. Outside assistance is unobserved. Reports of use during writing are a proxy, not verified provenance.

The standardized cue after recognition is intentionally independent of the draft. It shows an action that can differ from what the writer created. This is a feasibility manipulation of reconstruction and cue order. It cannot replace the Phase 3 original-draft comparison or establish an effect of actual drafting style. A reader rates apparent assistance on 48 standardized cards. Reader I and E fields are unused scheduling variables, never truth labels. Avoid interpreting agreement as ownership or plagiarism.

- Zero-based row ID, language flag fa, list v and version identify the schedule. I and E indicate offers at idea and draft stages, T indicates delayed testing, F selects fragments (0) or sentence (1), J selects goal-first (0) or action-first (1), order selects the first question. The recognition cue is only the goal. The same source questions follow hits, misses and foils. Answer codes 1/0 are yes/no, 2 unsure, null refusal. Confidence is joint, 0 guess through 3 high. Events include wall time, elapsed milliseconds since rendering started and tab visibility interruption. This is not calibrated reaction timing.
- The four rotations hold out two goals per topic each. Sixteen XOR schedules cross offers, display and delay. A paired flip reverses J. Each target cell has three items including both orders of the cue. Across the 128 lists each goal is new 32 times and old 96 times, exactly three times in each I×E×F×T×J cell. Allocate list numbers externally in random blocks separately by language. The item ordering is deterministic. Balance across lists does not ensure balance within a small cohort.
- Run `python summarize.py /private/path/result.json` on a complete non-demo export for descriptive counts. A skipped writing trial is excluded from attribution matching even if one stage was completed. Recognition counts still refer to scheduled targets. Do not fit the complete-panel Phase 5 model to these records.

## Audit and decision

Run `python audit.py` in this directory with Python 3.12, NumPy 2.3.5, scikit-learn 1.8.0 and Node 24. It re-embeds the TSV in the standalone file, checks all lists, all 512 displays, and runs the actual page script with a minimal simulated DOM in test.cjs. Both languages passed full writer, simulated return with checkpoint round-trip, reader, demo and private summary checks. Repeated builds produced matching HTML and CSV hashes. Browser rendering and real downloads remain unverified because the Chromium wrapper lacked its executable. Test these manually on target devices. No real participant sessions.

Character TF–IDF (3–5 grams) and logistic regression (C=10) predict J on each held-out topic after fitting on seven others. Balanced accuracy for sentences is 100% in both languages and for fragments 76.56% FA / 85.94% EN. This detects the templates, **not AI**. The strong contrast is a positive control and a risk of learning the task. Draft a more varied template set before a confirmatory study. Action-to-hint maximum lexical cosine fell from .6556 to .3204 FA and .3323 to .2284 EN after revising item 52. This is exploratory tuning on the same bank. Word lengths in the CSV are whitespace counts.

Optional `python semantic.py /path/to/trusted/snapshot` uses installed sentence-transformers and local multilingual weights only. It reports bidirectional top-1 translation retrieval and nearest within-topic competitor margins. The script was syntax checked only. No weights were available, so no embedding scores are claimed. Retrieval alone cannot assess equivalence. Before release, use independent bilingual reviewers for proposition preservation, fluency, ambiguity and difficulty. Flag additions, negations, and any translation with a competing interpretation. Blind readers to the schedule. Estimate J effects with writer and item uncertainty, including cross-language differences. Compare with real drafts in a distinct arm. Predefine exclusion and equivalence margins using pilot precision, obtain ethics review and informed consent and revise timing and missingness handling.

## Evidence refresh

Targeted search on delayed attribution, dialogue traces, psycholinguistic norms, Persian similarity and multilingual distribution shift. No systematic or quartile coverage claim.

- [Zindulka et al.](https://arxiv.org/abs/2509.11851) motivates delayed source questions. No primary CHI file incorporated.
- [Park et al., December 2026 preprint](https://arxiv.org/abs/2612.36315) motivates preserving suggestions and immediate decisions. We do not implement their attribution algorithm.
- [Psycholinguistic norming guide](https://pmc.ncbi.nlm.nih.gov/articles/PMC13407732/) motivates independent human validation.
- [FaMTEB](https://arxiv.org/abs/2502.11571) motivates explicit Persian evaluation. [MultiGhostBench](https://arxiv.org/abs/2609.02379) motivates distribution-shift checks. Its long-form benchmark cannot validate our short prompts.

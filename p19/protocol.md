# Phase 19 | Protocol for review, not registered

## Question

Does marking a scripted, incorrect source suggestion as AI instead of anonymous change source accuracy more when that specific wrong option is present? The planned primary contrast is the within-person difference in differences l in [README](README.md), two-sided. A positive estimate means a larger relative cost when the AI-labeled guess remains an option. It does not show why a participant selected it. Report all nine cell means, uncertainty, control differences, missingness and the two AI-minus-anonymous residuals even if the primary result is null.

## Instrument

Randomize items without replacement from 64 bilingual idea texts. Original sources are three arbitrary groups instead of the earlier writer, colleague and AI categories. This avoids conflating the advisor and a response category. No participant creates text here. Each block contains 30 study cards, 30 reviews and 30 tests in independently shuffled orders. At study the idea occupies an upper or lower slot. At review and test the idea is centered and the original source is absent. Each item has a single test, so the context question cannot follow a source test of the same item. Both context alternatives are positions. No advisor is visible at test.

| Design and review condition | Standard source | Replacement source | Slot only |
|---|---:|---:|---:|
| Balanced, no guess | 6 | 6 | 6 |
| Balanced, anonymous | 6 | 6 | 6 |
| Balanced, AI label | 6 | 6 | 6 |
| Focused, no guess | 4 | 4 | 6 |
| Focused, anonymous | 8 | 8 | 4 |
| Focused, AI label | 8 | 8 | 4 |

Each critical cell is split evenly across blocks. Balance true slot and correct option position separately within cell, not necessarily jointly or within block. The six-slot layout includes every ordered true/foil pair. The four-slot layout represents each group at least once. Standard offers truth versus the suggested or yoked foil. Replacement offers truth versus the remaining group, which is familiar from other trials. Programs add six congruent standard fillers (one per advisor label and true group) outside these counts. There are 18 incorrect and three correct guesses per block. A low reliability advisor could be rejected deliberately. Sequential learning, spillover across advisors, unknown label credibility, reading time and changed test difficulty threaten attribution. Estimate block-specific effects, inspect learning and separately pilot higher reliability before a definitive study. The focused design reallocates context and control trials. Choose one scheme prospectively. Never pool the two as exchangeable.

The third mode rehearses word recognition with 24 studied words and 24 lures, randomly assigned from 48 bilingual entries. Use this only to check operations. Translation, familiarity, length, baseline discrimination, ability to perceive slots, color-independent instructions and trial counts need separate norming. A new task has no issued study approval here.

## Files and quality control

Version 19-review contains mode, language, rows and events. Relative times are in milliseconds. Cues 0,1,2 denote none, anonymous and AI label. Probe 0,1,2 denotes standard, replacement and slot. Option position 0 means first in reading order. Group values 0–2 are the three sources. For slots 0 is upper and 1 is lower. For words 0 is new and 1 studied. Answers 3 and 4 are unsure and skip. Hidden flags include focus loss. No persistent subject code, absolute timestamp or network upload. Export names are random. Discarding state cannot remove an exported file.

Event arrays contain elapsed time, code, item index and a visibility flag. Browser codes 10 study, 20–22 review, 30–32 test prompt, 40 option reveal and 50 response. Word codes 60 study, 61 new prompt and 62 studied prompt. Study/review advance adds 100 to the onset code. The optional CLI groups files by language and design, checks event order, button values and RT consistency, rejects exact duplicate content and omits fillers. It cannot verify identity, genuineness or independent submissions.

Output rows follow the table in order, or new then studied for words. Columns count correct, wrong, unsure, skip, extreme RT and interrupted. Interruption at any recorded stage takes precedence, then skip, unsure, then RT outside 150–10,000 ms. These are engineering flags. The six descriptive estimates m,b,s,l,aR−gR,aC−gC average over exercise files with a usable binary trial in all nine cells if at least two such files exist. The label bounds assign every omitted trial adversarially in its own cell, including files with empty cells. They address missing binary outcomes, not selection into the experiment. No model selection or human scoring is run on these exports.

## Before any human deployment

1. Obtain independent language and human research review, define lawful consent, investigator contact, withdrawal, deletion, compensation and debriefing. Decide prospectively whether explicitly simulated advisors test the intended construct. Disclosure can change behavior. No public recruitment or automatic collection in this build.
2. Run a small usability and timing pilot before setting enrollment, attrition allowance, block length, minimum usable trials, exclusions and stopping rule. Keep pilots separate from confirmatory data. Freeze the item list and randomization code. Record language and accessibility failures without identifying text. Do not mix earlier formats or repeated sessions.
3. For the future primary analysis keep all randomized critical items in the accounting. Estimate the marginal probability interaction and cluster uncertainty across people and items. A proposed sensitivity fit is a crossed logistic model with probe by cue, block, position and language, random person and item intercepts and supported slopes. Standardize predicted probabilities over the target distribution, avoiding interpretation of a log-odds interaction as a probability difference. Analyze unsure and skipped outcomes separately and report missing-data bounds. Check carryover, side and order. The current precision simulation omits these random item effects.
4. For EEG use a validated lab implementation, independent word localizer, event triggers and a display photodiode. Measure dropped frames and jitter before data collection. Align to the centered item onset separately from option onset. Enforce a sufficient pre-option interval in the lab, and predefine handling of overlapping activity. Browser requestAnimationFrame precedes paint and cannot guarantee stimulus time. The rehearsal is self-paced, allows overlap and sends no hardware triggers.
5. Freeze artifact rules, baseline, common reference and trial minimums. Use P3/Pz/P4 at 500–900 ms after stimulus as a candidate window from phase 18. Check independent old versus new effects and reliability before interpreting source data. Baseline-correct with −200 to 0 ms after a controlled fixation. Distinguish item-, response- and eye-related activity. A separate localizer does not identify memory loss. Compare held-out-person predictive log loss against behavior and RT with preprocessing fitted inside training only, then replicate on new items. Retain the option of reporting the randomized behavioral contrast alone.

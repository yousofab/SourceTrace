# SourceTrace 14 | Draft for OSF Preregistration

**Status** Draft, not registered. No human sessions collected by this implementation. The team has inspected synthetic phase 13 and 14 results. Freeze a dated copy, instruments and analysis code at the chosen commit before access to human outcomes. Preserve deviations in a dated log. Do not upload personal records to GitHub or public OSF materials.

## Administrative items pending

Responsible investigator, contributors and conflicts, institution and applicable review determination, study contact, independent contact, field dates, recruitment channel, compensation, secure transfer, retention deadline, withdrawal deadline, approved cloud processor and data locations remain to be set. No blanket permission to collect data is inferred from this draft. Provide separate reviewed information sheets in each language before recruitment. Public demonstration is outside the study.

## Questions and design

1. Can adults complete a bilingual single-session fictional observer task with tolerable burden and adequate response quality?
2. Secondary directional prediction: initial-to-final increase in yes endorsements will be greater with a positive than a negative noninformative guess. This is immediate report revision, not a persistent memory or authorship claim.
3. Exploratory: does the first confidence rating improve prediction of initial binary correctness on other sessions in the same language?

One person, one language, one session. Adults 18+ fluent in the selected language. Screen prior public exposure and repeated entry separately. Exclude prior task exposure, duplicate participation and staff tests from the study set. Use the first eligible session for duplicates known by the operator. UUID alone does not establish identity. Do 3–5 usability walkthroughs per language outside analysis before locking a version. If the task changes, freeze and register the revised version before the pilot.

## Sampling and assignment

Target the first 20 eligible consented starts per language, without replacing incomplete visits or stopping on effect size. This is a feasibility budget. A single completion changes the within-language rate by five points. Count starts, completions, withdrawals and successfully imported files separately in a nonidentifying tally. Respect data deletion requests. No significance-based stopping. Do not infer completion from imports.

Uniform random choice of 64 lists. Shuffle 24 study episodes, then independently shuffle each fixed block of 12 probes. Each block contains the full crossing of idea status, writing status and three cue directions including no cue. Initial answer, optional confidence for binary answers, cue or no-cue reminder, final answer. No incentive for accuracy. The three cue conditions repeat the question, hence the no-cue arm estimates spontaneous revision, not the effect of testing versus no test.

## Endpoints and analysis

Primary feasibility criteria per language: at least 16 of 20 starts complete, median duration among imported sessions at most 15 minutes from first study screen through last response including the break, at least 80% of imports unflagged. Failure or unavailable denominator leads to review before expansion. Any privacy incident pauses expansion. These are investigator-proposed targets, not validated cutoffs.

Secondary contrast per session: average change of the yes indicator in eight positive-guess trials minus average change in eight negative-guess trials. No, unsure and decline do not count as yes. Report the mean across sessions, not individual trials. Report decline and unsure separately. Bound missing binary endorsements by allowing each decline to range independently from 0 to 1 respecting contrast sign. Report binary flip rates separately for each arm. These bounds omit entirely missing visits. Report language-specific results. No formal null-hypothesis testing. Percentile interval from 2,000 resampled sessions, seed 13, ranks 50 and 1,950 with at least five sessions. Conditional on the fixed item bank. Primary analysis retains all eligible imports. Repeat excluding flagged records as sensitivity analysis only.

QC flags at least five trials with either latency below 250 ms, three trials with a hidden page during either judgment or five trials with a declined judgment. Compute initial RT medians for visible binary responses between 250 and 60,000 ms. No automatic fraud designation. Timing is browser based. Consent and practice excluded. Record and investigate missing files, mobile interruptions and language differences.

Exploratory confidence analysis uses the locked session-held-out Brier procedure in README.md, no refitting on the held-out session. Report coverage, the four observed frequencies and all three models regardless of ranking. This is prediction of correctness, not recovery of a hidden strategy. Compare results with and without QC flags. No training on public demo visitors. No public raw data release.

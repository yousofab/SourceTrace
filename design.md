# What can the published margins identify?

Let H mean no AI support and A mean AI support. First letter is idea, second is elaboration. Among recognized targets with two forced binary answers, let p and q be probabilities of correct idea and text responses. For x = P(both correct), the four probabilities are x, q−x, p−x and 1−p−q+x. Nonnegativity gives max(0,p+q−1) ≤ x ≤ min(p,q). Each endpoint is attainable. No independence assumption is needed.

| True workflow | p | q | Both correct | Idea wrong only | Both wrong |
|---|---:|---:|---:|---:|---:|
| HH | .924 | .915 | .839–.915 | 0–.076 | 0–.076 |
| AH | .377 | .790 | .167–.377 | .413–.623 | 0–.210 |
| HA | .640 | .800 | .440–.640 | .160–.360 | 0–.200 |
| AA | .793 | .892 | .685–.793 | 0–.099 | 0–.108 |

With AH, the response HH means AI assistance at ideation is omitted. With HA, AA adds AI assistance at ideation. Both answers match the final stage. Subtracting these mirror-event probabilities yields +.053 to +.463 at the central inputs. Under conditional independence AH→HH would be .623 × .790 = .49217 and HA→AA .360 × .800 = .288. Thus even a conspicuous difference is compatible with independent errors. The contrast is descriptive and cannot identify copying the final-stage label.

Inputs are separately fitted GLMM predictions (Zindulka et al., Tables 3 and 4). This exercise assumes compatible estimands for the same recognized population, response support and weighting. Verify conditional versus population predictions, missingness and random effects before treating them as coherent margins. Extremizing over the four printed marginal 95% intervals gives −.054 to +.567. This rectangle is a sensitivity check, **not** a confidence interval. It ignores covariance. No test of significance is justified from it.

## Phase 2 audit

1. Inspect [the authors' OSF record](https://osf.io/dvkj9/) for license, codebook, versions, exclusions and analysis code. This review could not inspect the files. Record checksums outside the participant tree. Do not redistribute raw writing. If only margins are available, keep the bounds and label the paired audit infeasible.
2. Require pseudonymous writer, unique trial within writer, prompt, target/foil class, actual help at each stage, recognition, both responses and their missingness. Check whether assignment equals use. Reconcile 40 targets plus 8 known-topic and 12 new-topic foils per complete writer before exclusions. Test for response options beyond binary. Never manufacture pairs from independent rows.
3. Refit the published analyses and compare predictions under identical standardization. Tabulate miss and four responses by workflow, plus foil false alarms. Report both recognized-only and all-target risks, missing records and directional errors. Resample whole writers preserving paired conditions, with prompt sensitivity and explicit uncertainty over limited prompts.
4. Fit a two-part baseline for recognition and independent reports conditional on workflow, writer and prompt. Compare a regularized bivariate Bernoulli model adding residual log odds ratio log(P11 P00 / P10 P01) for paired correctness. Evaluate held-out log score and calibration by writer and by unseen prompt separately. Correlated writer propensities can mimic coupling. Simulate independent, shared-bias and label-copying generators, check recovery and false positives before interpreting latent parameters. One conditional table has three free probabilities. Unrestricted guessing, binding and copying cannot all be inferred from it.

## Smallest discriminating experiment

Question — after identical recognition, does reinstating the final wording change attribution compared with reinstating the original idea? This tests sensitivity to retrieval evidence. A display effect alone cannot separate episodic retrieval from stylistic inference.

- Encode balanced HH, AH, HA, AA tasks. Log exposures, exact accepted text, editing and elapsed time. Keep presentation and motor requirements comparable. Retain the blocked workflow for replication. Treat interleaved workflows as a separate transfer study.
- At day 7 present a common independent paraphrase for old/new recognition with matched foils. Validate that paraphrases preserve identity and mask provenance. Randomize **after** recognition among recognized targets to reinstatement of either original keywords or final wording. Hide labels, histories and formatting. Counterbalance question order. Never test one item twice. Match duration and record reading time. The two displays differ in length and diagnosticity. Add a matched-length semantic control before claiming a wording mechanism.
- Primary contrast within AH is P(report HH | final display) minus P(report HH | idea display) among pre-randomization recognized targets. Analyze as assigned, with writer and prompt effects and marginal risk differences. Record both responses before confidence. Separate omissions from wrong answers. Report HA→AA as a planned mirror check, plus single-stage errors and HH/AA control cells. A generic inclination to choose H should also affect the other workflows. A change in the second response with question order suggests anchoring. Ask independent unexposed readers to infer provenance from identical displays to quantify stylistic leakage.
- If the final display raises both mirror errors, test retrieval dependence across prompts. If only AH shifts, investigate self-generation and editing differences. If the interval excludes a practically important display effect in both directions, deprioritize retrieval display. Wide intervals are inconclusive. Prespecify the smallest worthwhile effect with users before collecting outcomes. Neither a null nor a positive display effect proves an encoding deficit.
- Obtain human research review and consent before recruitment. Minimize text retention and avoid personal prompts. Predefine attrition sensitivity, missing-response bounds, debriefing and deletion. No covert monitoring or judgments of misconduct.

## Cost stress test

For m matched pairs of different AH items per returning writer, discordance s, risk difference d and intrawriter correlation r between pair differences, the approximate variance of a writer mean is (s−d²)[1+(m−1)r]/m. Use a normal approximation with two-sided 5% alpha and 80% power, then inflate for 80% return. With m=4, s=.40 and r=.10, effects of 3, 5, 8 and 10 points require respectively 1,132, 406, 157 and 100 completers. These are speculative inputs, unrelated to the 5.3-point bound. Four pairs require eight recognized AH items per writer. Randomize displays in balanced blocks within workflow and retain incomplete blocks in analysis. Pilot recognition yield, return, prompt variance and fatigue. Simulate crossed effects and incomplete blocks before budgeting. This calculation does not power an interaction or noninferiority claim.

## Only then test encoding and adaptation

Randomize cue timing (at the next stage onset versus displaced within that stage) and message (true prior-stage assistance versus a neutral matched task message). Keep count, duration and salience fixed. Include a no-message benchmark and same-assistance transitions. Measure perceived segmentation separately. Equalize time since idea or vary lag explicitly. A timing advantage shared by neutral messages favors an interruption explanation.

Primary encoding endpoint is recognition AND both assistance decisions correct over **all** old targets. Require a separate prespecified noninferiority margin for content recognition alongside false alarms and an independent content test. A drop in errors caused by more misses fails. Evaluate a learned policy only with randomized cue data, using pre-decision features and held-out writers and prompts. Compare equal-budget random, switch-only, fixed AH and predicted benefit. Stop adaptive development if a simpler rule matches its validated utility. If the application only needs accurate reporting with records available, compare direct lookup on accuracy, time and workload before building a memory aid.

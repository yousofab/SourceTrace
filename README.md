# SourceTrace • Phase 19

[Label and context design](p19/README.md) · [Persian report](p19/REPORT.fa.md) · [Offline exercise](p19/index.html) · [Interactive results](p19/results.fa.html) · [Reports 1–19](p9/Reports.fa.html)

The new technical rehearsal separates advisor labels, availability of a suggested response and source-free spatial questions. Simulations show when a common EEG shift can mislead model comparison. Phase 18 data support a randomized negative control only. No human AI-label effect is claimed. Download the HTML files and open them locally.

## Phase 18

[Human EEG benchmark](p18/README.md) · [Persian report](p18/REPORT.fa.md) · [Cross-study transfer](p18/transfer.csv) · [Reports 1–18](p9/Reports.fa.html)

Secondary analysis of public word and object recognition EEG. Parietal group differences warrant further study. Incremental prediction and cross-study decoding remain uncertain. Phase 17 mechanisms remain unvalidated.

## Phase 17

[Conditional identification](p17/README.md) · [Persian report](p17/REPORT.fa.md) · [Validation](p17/validation.csv) · [Offline walkthrough](p17/index.html) · [Reports 1–17](p9/Reports.fa.html)

Synthetic benchmark only. No human or EEG findings.

## Phase 16

[Delayed study](p16/README.md) · [Persian report](p16/REPORT.fa.md) · [Audit](p16/audit.csv) · [Protocol draft](p16/protocol.md) · [Reports 1–16](p9/Reports.fa.html)

Synthetic review kit only. Public demo unchanged.

## Phase 15

[Recovery results](p15/REPORT.fa.md) · [Station and analysis](p15/README.md) · [Pilot addendum](p15/protocol.md) · [Persian reports 1–15](p9/Reports.fa.html)

Synthetic design audit. No human outcomes. Public demo remains the frozen Phase 14 instrument.

## Phase 14

[Try the bilingual demo](https://yousofab.github.io/SourceTrace/) · [Research methods](p14/README.md) · [Preregistration draft](p14/preregistration.md) · [Persian reports 1–15](p9/Reports.fa.html) · [Offline dashboard](p14/dashboard.html)

The demo sends no responses. Only consented private files are eligible for researcher-mediated cloud import. Never post study data to GitHub. All calibration benchmarks are synthetic.

## Phase 13

[Downloadable no-save demo](docs/index.html) · [Local pilot](p13/index.html) · [Offline research dashboard](p13/dashboard.html) · [Protocol](p13/protocol.md) · [Persian reports 1–13](p9/Reports.fa.html) · [Methods](p13/README.md)

Download raw HTML to run locally. No published participant data. Do not attach responses, backups or identifiers to issues. This is a feasibility prototype for fictional source judgments. Human validation pending.

## Phase 12

[Open in GitHub Codespaces](https://codespaces.new/yousofab/SourceTrace) · [Offline app](p12/index.html) · [Persian reports 1–12](p9/Reports.fa.html) · [Methods and private registry](p12/README.md) · [Benchmark](p12/benchmark.csv)

Synthetic strategy-switching study. Keep port 8120 private. Only explicitly deposited results enter the workspace SQLite database. Back up privately. No human validation.

## Phase 11

[Robustness and identification](p11/README.md) · [Offline rehearsal](p11/index.html) · [Persian reports 1–11 with B Nazanin](p9/Reports.fa.html) · [Planning](p11/planning.csv)

Synthetic observer study. Added uncued trials and tested whether persistent participant strategies can be separated from trial-level mixtures. No human recruitment target established.

## Phase 10

[Offline bilingual memory task](p10/index.html) · [Persian reports 1–10 with B Nazanin](p9/Reports.fa.html) · [How it works](p10/README.md) · [Model audit](p10/holdout.csv)

Download raw HTML to rehearse. The new vignette task tests memory for fictional source labels and is separate from the co-writing task. All results are simulations.

## Phase 9

[Offline Bayesian rehearsal](p9/index.html) · [Persian reports with embedded B Nazanin](p9/Reports.fa.html) · [Design comparison](p9/README.md) · [Fresh evaluation](p9/holdout.csv)

Download raw HTML to run offline. Simulated evidence only. Fixed randomized half-probing remains the rehearsal default.

## Phase 8

[Synthetic participants](p8/README.md) · [گزارش فارسی](p8/REPORT.fa.md) · [Planning](p8/power.csv) · [Missingness](p8/missing.csv)

Run `sh p8/run.sh` for the simulation audit. No participant observations or calibrated human replicas.

## Phase 7

[Offline rehearsal](p7/index.html) · [گزارش فارسی](p7/REPORT.fa.md) · [Allocation and bilingual checks](p7/README.md) · [Design comparison](p7/residual.csv)

Download raw HTML for v7. The 32-target lists are for rehearsal. Human validation pending.

## Phase 6

[Standalone bilingual rehearsal](p6/index.html) · [گزارش فارسی](p6/REPORT.fa.md) · [Methods & evidence](p6/README.md) · [Bank](p6/items.tsv)

Download the raw HTML and open offline. Feasibility only, human validation pending.

## Phase 5

[Mechanism recovery](p5/README.md) · [گزارش فارسی](p5/REPORT.fa.md) · [Pilot changes](p5/protocol.md)

Run `sh p5/run.sh` offline. Simulations and secondary aggregate analysis only.

## Phase 4

[Joint models and sampling](p4/README.md) · [گزارش فارسی](p4/REPORT.fa.md) · [Draft protocol](p4/protocol.md) · [Design audit](p4/holdout.csv)

Run `sh p4/run.sh` from the root. All Phase 4 inputs are included. Direct CHI trial-level replication remains open.

## Phase 3

[Methods and results](p3/README.md) · [گزارش فارسی](p3/REPORT.fa.md) · [Simulation output](p3/validation.csv) · [Design comparison](p3/prompts.csv)

Run `sh p3/run.sh` with NumPy and SciPy. Primary CHI replication remains open.

## Phase 2

[Phase 2 findings](PHASE2.md) · [گزارش فارسی](PHASE2.fa.md) · [Reproduce](REPRODUCE.md)

Aggregate checks and an independent two-attribute memory benchmark completed. CHI participant data unavailable. The original Phase 1 record follows.

**When does the final draft change what writers remember about AI help?**

Decision on 21 December 2026 — proceed with a paired-response audit. Defer adaptive interfaces and participant recruitment. Working name only. The project concerns memory for documented assistance at two writing stages. It cannot adjudicate authorship, plagiarism or intent.

- [گزارش تصمیم مرحله اول](REPORT.fa.md)
- [Prior work and search limits](evidence.md)
- [Identification, experiment and decision thresholds](design.md)
- [Search records](search.json) · [bounds](bounds.csv) · [design sensitivity](planning.csv)
- [Project roles](CONTRIBUTORS.md)

For the original standalone Phase 1 tests use Python 3.9+.

```sh
python audit.py
python -m unittest -v test_audit
git diff --exit-code -- bounds.csv planning.csv
```

Phase 1 calculations use published predicted percentages or hypothetical planning values. In Phase 1 there were no individual data, model training, causal effect estimates, ethics approval or preregistration. The next decision depends on paired data access. Keep participant material outside Git.

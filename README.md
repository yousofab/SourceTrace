# SourceTrace • Phase 2

[Phase 2 findings](PHASE2.md) · [گزارش فارسی](PHASE2.fa.md) · [Reproduce](REPRODUCE.md)

Aggregate checks and an independent two-attribute memory benchmark completed. CHI participant data unavailable. The original Phase 1 record follows.

**When does the final draft change what writers remember about AI help?**

Decision on 21 December 2026 — proceed with a paired-response audit. Defer adaptive interfaces and participant recruitment. Working name only. The project concerns memory for documented assistance at two writing stages. It cannot adjudicate authorship, plagiarism or intent.

- [گزارش تصمیم مرحله اول](REPORT.fa.md)
- [Prior work and search limits](evidence.md)
- [Identification, experiment and decision thresholds](design.md)
- [Search records](search.json) · [bounds](bounds.csv) · [design sensitivity](planning.csv)
- [Project roles](CONTRIBUTORS.md)

Run from this directory with Python 3.9+ and no dependencies.

```sh
python audit.py
python -m unittest -v
git diff --exit-code -- bounds.csv planning.csv
```

Phase 1 calculations use published predicted percentages or hypothetical planning values. In Phase 1 there were no individual data, model training, causal effect estimates, ethics approval or preregistration. The next decision depends on paired data access. Keep participant material outside Git.

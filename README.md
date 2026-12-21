# SourceTrace • Phase 1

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

All calculations use published predicted percentages or hypothetical planning values. No individual data, model training, causal effect estimates, ethics approval or preregistration. The next decision depends on paired data access. Keep participant material outside Git.

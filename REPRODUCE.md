# Phase 2 reproduction

Run from the root with Python 3.9+.

```sh
python audit.py
python phase2.py
python alternatives.py
python benchmark.py
python -m unittest -v test_audit test_phase2
git diff --exit-code -- '*.csv'
```

With a local copy of the combined-response workbook and openpyxl 3.1.5 use `python benchmark.py /absolute/path/Raw_Data_R_K.xlsx`. No primary CHI file adapter is asserted. Do not use the comparison study as CHI input.

For later use only, `python paired.py /absolute/path/normalized.csv` expects this exact header.

```csv
writer,trial,prompt,kind,truth,old,response
```

Use pseudonymous identifiers without text. One row per writer and trial. Kind target, known or novel. Truth HH, AH, HA or AA for targets only, otherwise empty. Old 1 for recognized and 0 otherwise. Response two letters in the same order only for old=1. The script rejects partial blocks and missing or extra fields. Resolve ambiguous answers and report exclusions separately before normalization. The output key miss means an old=0 response, a correct rejection on foils. The two differences pool trials and resample whole writers. A missing bootstrap denominator suppresses that interval. Prompt effects, source mapping, missingness sensitivity and GLMM refits still require the original data. Synthetic fixtures test software only.

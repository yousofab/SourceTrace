set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
python build.py
node test.cjs
python compare.py
python holdout.py
python reports.py
python fontcheck.py

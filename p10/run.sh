set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
python build.py
node test.cjs
python recover.py
python summary.py
python holdout.py
python ../p9/reports.py
python ../p9/fontcheck.py
python checks.py

set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python build.py
node test.cjs
python audit.py
python check.py
python ../p9/reports.py

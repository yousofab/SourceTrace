set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python build.py
python audit.py
python group.py
python check.py
python integration.py
python ../p9/reports.py
sh windows.sh

set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
python checks.py
python replay.py
python recover.py
python missing.py
python power.py
python followup.py

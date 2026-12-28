set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
python build.py
python audit.py
python align.py
python controls.py
python review.py
python residual.py

set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
python recovery.py
python cue.py
python -m unittest -v test_phase5

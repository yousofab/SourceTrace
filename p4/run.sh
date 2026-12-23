#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
for module in external panels predict auxiliary efficiency holdout; do
    python -m "p4.$module"
done
python -m unittest -v

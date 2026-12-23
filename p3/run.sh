#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
for module in ratings recovery scale hierarchy validation prompts; do
    python -m "p3.$module"
done
python -m unittest -v

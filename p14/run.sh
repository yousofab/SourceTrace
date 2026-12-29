set -eu
cd "$(dirname "$0")"
python build.py
node audit.cjs
python ../p9/reports.py
python checks.py
sh windows.sh

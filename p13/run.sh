set -eu
cd "$(dirname "$0")"
python build.py
python audit.py
python ../p9/reports.py
python checks.py
sh windows.sh

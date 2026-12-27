#!/bin/sh
# Runs both checks. Exit code 0 only if every check passes. Needs Python 3 with numpy and mpmath (PYTHON=... to choose it).
cd "$(dirname "$0")" || exit 1
PY="${PYTHON:-python3}"
mkdir -p logs
st=0
for f in check_constants check_covering; do
  "$PY" "code/$f.py" > "logs/$f.log" 2>&1 || { st=1; echo "FAILED: $f"; }
  tail -n 1 "logs/$f.log"
done
[ $st -eq 0 ] && echo "ALL CHECKS PASSED"
exit $st

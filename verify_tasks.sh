#!/bin/bash
# verify_tasks.sh — prove every reference solution passes its hidden tests
set -u
AB="$(cd "$(dirname "$0")" && pwd)"
PY=~/dev/llm-benchmark/.venv/bin/python
PASS=0; FAIL=0
for d in "$AB"/tasks/task_*; do
  MOD=$(cat "$d/module.txt")
  rm -rf "$AB/sandbox/run"; mkdir -p "$AB/sandbox/run"
  cp "$d/test_solution.py" "$AB/sandbox/run/"
  cp "$d/solution.py" "$AB/sandbox/run/$MOD.py"
  if $PY -m pytest "$AB/sandbox/run/test_solution.py" -q --no-header -p no:cacheprovider > "$d/.verify.log" 2>&1; then
    echo "OK   $(basename $d) ($MOD)"; PASS=$((PASS+1))
  else
    echo "FAIL $(basename $d) ($MOD)"; grep -E "FAILED|ERROR|assert" "$d/.verify.log" | head -3; FAIL=$((FAIL+1))
  fi
done
echo "=== $PASS passed, $FAIL failed ==="
exit $FAIL

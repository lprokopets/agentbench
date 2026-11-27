#!/bin/bash
# run_gauntlet.sh — full agentbench across the 4 local models, sequentially.
# Each model: set default in model_settings, restart server, wait ready, run harness.
# Resume mode: comment out models already scored.
set -u
PY3=python3
VENV=python3
AB="$(cd "$(dirname "$0")" && pwd)"
SRV=~/.local/share/omlx-inkling-bench-server.sh

set_default() {
  $PY3 - "$1" <<'PYEOF'
import json, sys
from pathlib import Path
p = Path.home()/".omlx/model_settings.json"
d = json.loads(p.read_text())
for k,v in d["models"].items():
    if isinstance(v,dict): v["is_default"]=False; v["is_pinned"]=False
d["models"][sys.argv[1]]["is_pinned"]=True
d["models"][sys.argv[1]]["is_default"]=True
p.write_text(json.dumps(d,indent=2))
PYEOF
}

wait_ready() {
  for i in $(seq 1 60); do
    R=$(curl -s -m 2 http://127.0.0.1:8117/v1/models -H "Authorization: Bearer $AUTH" 2>/dev/null)
    echo "$R" | grep -q "\"$1\"" && return 0
    sleep 5
  done
  echo "SERVER NOT READY for $1"; return 1
}

run_model() {  # model_id label
  set_default "$1"
  pkill -f "omlx serve" 2>/dev/null
  for i in $(seq 1 24); do lsof -ti :8117 >/dev/null 2>&1 || break; sleep 2; done
  lsof -ti :8117 | xargs kill -9 2>/dev/null; sleep 2
  nohup $SRV > ~/dev/llm-benchmark/logs/agentbench-$2.launch.log 2>&1 &
  # server must LIST the model AND it must be default-loaded before harness runs
  for i in $(seq 1 60); do
    curl -s -m 2 http://127.0.0.1:8117/v1/models -H "Authorization: Bearer $AUTH" 2>/dev/null | grep -q "\"$1\"" && break
    sleep 5
  done
  curl -s -m 2 http://127.0.0.1:8117/v1/models -H "Authorization: Bearer $AUTH" | grep -q "\"$1\"" || { echo "SERVER NOT READY for $1"; return 1; }
  sleep 5
  $VENV $AB/harness.py --model "$1" --label "$2" 2>&1 | tail -4
}

# run_model qwen36-35b-oq4e-mtp   jundot-oq4e   # DONE: 9/10 @ 12.25s
run_model inkling2mini-oq4e-mtp inkling-oq4e
run_model inkling2mini-oq3e-mtp inkling-oq3e
run_model gemma4-26b-qat        gemma4-26b-qat
echo "GAUNTLET DONE $(date)"

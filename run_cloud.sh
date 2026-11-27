#!/bin/bash
# run_cloud.sh — agentbench cloud bracket via OpenRouter, identical harness.
set -u
VENV=python3
AB="$(cd "$(dirname "$0")" && pwd)"
KEY="${OPENROUTER_API_KEY:?set OPENROUTER_API_KEY in env}"
OR="https://openrouter.ai/api"

for m in openai/gpt-6-luna meta/muse-spark-1.3-contributor deepseek/deepseek-v4.1-flash; do
  label=$(echo "$m" | tr '/:' '__')
  echo "=== $m ($label) ==="
  $VENV $AB/harness.py --model "$m" --base-url "$OR" --api-key "$KEY" --label "$label" 2>&1 | tail -4
done
echo "CLOUD BRACKET DONE $(date)"

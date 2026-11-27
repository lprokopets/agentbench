# agentbench — exec-verified coding+agentic battery

Private, novel, exec-scored (pytest) — no LLM judge, no public-bench cousins.
Authored 2026-11-23.

## Scoring
- Up to 4 attempts per challenge; failed attempts feed the pytest output back
  to the model (repair loop).
- **Score = total wall-clock across ALL attempts ÷ challenges solved.**
  Unsolved challenges still contribute their attempt time.
- Report: solved/attempts, per-task walls, tokens.

## Layout
- `tasks/task_XX/{task.md, test_solution.py, solution.py}` — 10 challenges:
  edge cases, state machines, buggy-code repair, API traps.
- `verify_tasks.sh` — proves every reference solution passes its own tests.
- `harness.py` — the loop; any OpenAI-compatible endpoint works:
  `harness.py --model MODEL --base-url URL [--api-key KEY] --label LABEL [--tasks 01,02] [--extra '{"enable_thinking": true, "max_tokens": 8192}']`
- `run_gauntlet.sh` / `run_cloud.sh` — local / OpenRouter brackets.
- `results/` — not committed (machine-local endpoints and model labels).

## Model comparison (10 tasks, 4 attempts, s/challenge)
| Model | Solved | s/chal |
|---|---|---|
| v100 qwen27b (thinking, budget 768) | 10/10 | 5.29 |
| GPT-6 Luna (cloud) | 10/10 | 8.04 |
| v100 qwen27b (no-think) | 8/10 | 9.83 |
| Jundot Qwen3.6-35B oQ4e (local) | 9/10 | 12.25 |
| DeepSeek v4.1 Flash (cloud) | 9/10 | 29.64 |
| Gemma-4-26B QAT (local) | 9/10 | 34.86 |
| Inkling-2-Mini oQ4e (local, omlx 0.8.4) | 10/10 | 45.51 |
| v100 qwen27b (full think) | 10/10 | 165.85 |

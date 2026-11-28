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

### 2026-11-28 warm-up pass

Every run was preceded by a 3 × 256-token warm-up. Both RTX 3060 models were resident simultaneously (shared 12 GB), so their timings are pessimistic.

| Model | Hardware | Solved | s/chal |
|---|---|---|---|
| Qwen3.8-27B (Lapilli) | V100 32GB | 9/10 | 7.67 |
| Qwen3.8-27B (ninfer) | V100 32GB | 9/10 | 7.85 |
| Qwen3.6-35B-A3B (ninfer) | V100 32GB | 8/10 | 9.73 |
| Qwen3.6-35B-A3B oQ4e MTP d2 | M1 Ultra 64GB | 8/10 | 17.17 |
| Ternary-Bonsai-2.5-27B | RTX 3060 12GB | 9/10 | 18.69 |
| Inkling 2 Mini (Lapilli) | V100 32GB | 10/10 | 21.19 |
| Qwen3.6-35B-A3B | RTX 3060 12GB | 7/10 | 34.72 |
| Inkling 2 Mini (ninfer) | V100 32GB | 10/10 | 54.45 |

Warm-up mattered most for Lapilli Qwen (10.03 → 7.67 s/chal) and Inkling (65.48 → 54.45). Full tables, incl. llm-benchmark, in `results/RESULTS-2026-11-28.md`.

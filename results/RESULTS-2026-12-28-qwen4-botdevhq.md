# agentbench — 2026-12-28 — Qwen4-35B-A3B MLX-24GB (botdevhq) on M4 Mac mini 24 GB

Model: `botdevhq/Qwen4-35B-A3B-MLX-24GB` (25.9 GiB pack, 13.9 GiB loaded,
PLE table disk-mapped) served by **mlx-serve v26.12.4-botdev.12** via
`botdev-local` 0.2.7, 32K ctx, MTP on.

## Result

| Label | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| qwen4-botdevhq | **11/14** | 27 | 371.4 s | **33.76** |

Raw: `results/qwen4-botdevhq.json`.

## Read

* 11/14 with 27 attempts, 371.4 s — 33.76 s/challenge, within 7% of Sushi's
  31.55 and 8x faster than dotori's 552.81, at 13.9 GiB resident.
* Most tasks solved on the first attempt (~5-9 s each). Misses: `task_09`
  2 failed / 7 passed, `task_11` 1 failed / 12 passed, `task_14` 3 failed /
  9 passed — real assertion failures, not truncation.
* llm-benchmark full suite: **725/810** in 146.1 min at 16.1 answer tok/s —
  best Qwen4 score (Sushi 717, Splash 697, dotori 584).

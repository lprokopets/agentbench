# agentbench — 2026-12-27/28 — Qwen4-35B-A3B on dotori (M4 Mac mini 24 GB)

Model: `sciencemj/Qwen4-35B-A3B-4bit-dotori-16GB-Mac` (32.7 GB pack, experts
streamed from SSD, ~7 GB resident) served by **dotori** (`uvx dotori serve`,
MLX), 32K ctx, turbo mode on, bearer auth.

## Result

| Label | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| qwen4-dotori | **9/14** | 35 | 4975.3 s | **552.81** |

Raw: `results/qwen4-dotori.json`.

## Read

* Slowest agentbench pass recorded here: 552.81 s/chal, ~17x Sushi's 31.55 and
  ~4x Neutrino-2's 143.56. Average attempt generation was minutes long because
  every token pulls experts off the SSD.
* 5 misses, 4 attempts each: `task_09`, `task_12`, `task_14` fail at pytest
  collection (1 error — import/syntax error from a truncated reply), `task_11`
  3 failed / 10 passed, `task_13` 11 failed / 2 passed.
* On the first run dotori wrote a solution with an infinite loop, tripping the
  120 s pytest timeout; that exposed a harness bug (`TimeoutExpired.stdout` is
  bytes, `(e.stdout or "") + str` raised TypeError) — fixed in `harness.py`,
  decode bytes before appending the timeout note.

Same pack's llm-benchmark full suite: **584/810** in 252.4 min at 10.1 answer
tok/s — weakest of the three Qwen4 engines (Sushi 717, Splash 697).

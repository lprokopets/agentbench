# agentbench — 2026-12-28 — Gemma 4 26B-A4B IT QAT Q4_0, text-only, thinking off (M4 Mac mini 24 GB)

Model: `google/gemma-4-26B-A4B-it-qat-q4_0-gguf` — model only (no mmproj),
served by llama.cpp 1.2.0 build 13368 (`llama-server -ngl 999 -fa on -c 32768
--cache-type-k/v q8_0 --jinja -rea off`), 14.3 GB RSS, 32K ctx.

## Result

| Label | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| gemma4-26b-qat-nothink | **11/14** | 28 | 1524.8 s | **138.62** |

Raw: `results/gemma4-26b-qat-nothink.json`.

## Read

* 11/14 matching botdevhq's count, but 4x slower per challenge (138.62 s/chal,
  28 attempts). Misses `task_02` (1 failed / 11 passed), `task_11`
  (1 failed / 12 passed), `task_14` (3 failed / 9 passed) — real assertions.
* llm-benchmark full suite with thinking off: **628/810** in 79.7 min at
  32.7 answer tok/s — fastest wall clock of the local set, mid-pack quality.

# 2026-12-21 pass — OXIL 0.2.1 Swift-Qwen4-35B-A3B MLX-4bit + DFlash2

Hardware: Mac Studio M1 Ultra 64 GB, OXIL 0.2.1 (Homebrew) serving
`ukisai/Swift-Qwen4-35B-A3B-MLX-4bit` (31.56 GB, Direct Metal 4, MTP,
TQ4 KV, 1M ctx) plus `RadixArk/Qwen4-35B-A3B-Dflash2` on `127.0.0.1:8080`.
Weights on external drive (`/Volumes/StudioData`). Thinking mode is a
server default (`oxil config set reasoning off|high` + restart); the
battery also sent per-request `enable_thinking`. Smoke: `SWIFT-SMOKE-OK`
with empty `reasoning_content` in think-off.

## Agentbench (14 tasks, 4 attempts)

| Mode | Solved | Wall | s/chal | Attempts |
|---|---|---|---|---|
| thinking off | 9/14 | 272 s | **30.26** | 32 |
| thinking **on** | **10/14** | 768 s | 76.83 | 31 |

Think-on is the extra solve: **task_02** (think-off 4/4 fail). Both modes
miss task_09, task_11, task_13, task_14 (4 failed attempts each). Opposite
of the same-day Mistral 95B pass (think-off 14/14, think-on 11/14): this
Qwen4 4-bit pack *gains* a coding solve from reasoning, at 2.8× wall.
Still well behind OXIL Mistral think-off (14/14 @ 14.36) and oMLX Qwen4
oQ6e (13/14 @ 12.23).

## llm-benchmark full battery (810 points)

| Mode | Score | Wall | tok/s | AIME | GPQA | MMLU-Pro |
|---|---|---|---|---|---|---|
| thinking off | 608/810 | **13.0 m** | 99.0 | 12/20 | 13/20 | 15/20 |
| thinking **on** | **669/810** | 59.5 m | 108.0 | 15/20 | 15/20 | 17/20 |

Think-on recovers +61 points (AIME +3, GPQA +2, MMLU-Pro +2) at 4.6×
wall. Decode ~100–108 tok/s — ~2× the Mistral Q2.5-FITQ pack (~51 tok/s).
Core coding is near-clean both modes; think-on drops `coding_regex` to 0
and think-off drops `coding_async_debug` to 8. Scorecards:
`quality_20261221_033403` (off), `quality_20261221_040041` (on).

## Verdict

- **Do not adopt Swift-Qwen4-MLX-4bit as the Studio default.** Quality
  loses to OXIL Mistral 95B think-off (716/810, 14/14) and oMLX Qwen4 oQ6e
  (710/810, 13/14 @ 12.23 s/chal). The 4-bit MLX pack is a speed lane, not
  a quality lane.
- Unlike Mistral-on-OXIL and Qwen3.8-oQ8, **thinking-on is the better
  quality mode** here (+1 agentbench, +61/810). Wall-clock still prefers
  think-off (13 min vs 60 min). Len's wall-clock priority: think-off if
  you must run this pack; think-on only when the extra AIME/GPQA points
  matter.
- Keep OXIL Mistral think-off for solve quality; keep oQ6e for
  agentbench wall.

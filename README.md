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

### 2026-12-26 pass — Nemotron-Cascade-3-30B-A3B oQ2.7e (oMLX, M4 Mac mini 24 GB)

First Cascade bracket on the 14-task battery. See
[the dated results](results/RESULTS-2026-12-26-cascade.md).

| Mode | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| thinking off | 8/14 | 34 | 784.5 s | **98.06** |
| thinking on | 9/14 | 31 | 6,480.8 s | 720.08 |

Thinking buys **one extra solve for 8.3× the wall clock**. In thinking-off mode
the failure shape is edge-case, not structural: five of six misses fail the last
hidden test after a near-right first attempt (`1 failed, 12 passed`), and the
repair loop does not converge, so attempts 2–4 buy wall-clock without solves. In
thinking-on mode four tasks fail at pytest *collection* instead — the reply
exhausts `max_tokens: 8192` while still inside the thinking block, so the code
block arrives truncated and the module cannot be imported. On the
same endpoint the 21-prompt llm-benchmark suite scored 166/210 with thinking on,
losing 4 prompts to the 16K thinking cap.

Environment note: `harness.py` invokes pytest with `--timeout=30`, so that venv
needs **pytest + pytest-timeout**, not just pytest — without the plugin every
attempt fails on argument parsing and the run looks like a 0/14 model.

### 2026-12-27 pass — Qwen4-35B-A3B on dotori (M4 Mac mini 24 GB) — 9/14

See [the dated results](results/RESULTS-2026-12-27-qwen4-dotori.md).
`uvx dotori serve` on the 32.7 GB SSD-offload pack (~7 GB resident), 32K ctx.

| Label | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| qwen4-dotori | **9/14** | 35 | 4975.3 s | **552.81** |

Slowest pass here (~17x Sushi). Three of five misses fail pytest collection
from truncated replies. First run crashed the harness on a 120 s pytest
timeout wrapping an infinite-loop solution — `TimeoutExpired.stdout` is bytes;
`harness.py` now decodes it. llm-benchmark: 584/810 @ 252.4 min.

### 2026-12-28 pass — Gemma 4 26B-A4B IT QAT Q4_0, text-only, thinking off — 11/14

See [the dated results](results/RESULTS-2026-12-28-gemma4-26b-qat-nothink.md).
`llama-server` (llama.cpp 1.2.0), no mmproj, q8_0 KV, 32K ctx, 14.3 GB RSS.

| Label | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| gemma4-26b-qat-nothink | **11/14** | 28 | 1524.8 s | **138.62** |

Same count as botdevhq at 4x the time per challenge. Misses `task_02`,
`task_11`, `task_14`. llm-benchmark: 628/810 @ 79.7 min.

### 2026-12-28 pass — Qwen4-35B-A3B MLX-24GB (botdevhq, mlx-serve) — 11/14

See [the dated results](results/RESULTS-2026-12-28-qwen4-botdevhq.md).
`botdev start 24gb` → mlx-serve v26.12.4-botdev.12, 32K ctx, MTP, 13.9 GiB
resident, PLE table disk-mapped.

| Label | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| qwen4-botdevhq | **11/14** | 27 | 371.4 s | **33.76** |

Most tasks solved first try in 5–9 s. Misses `task_09`, `task_11`, `task_14`
(assertion failures). llm-benchmark: 725/810 @ 146.1 min.

### 2026-12-27 pass — Qwen4-35B-A3B on Sushi 1.11.2 (M4 Mac mini 24 GB) — 12/14

See [the dated results](results/RESULTS-2026-12-27-qwen4-sushi.md).
`sushi serve` with Sushi-STQ-3bpw pack (53 GB on disk, 17.8 GB resident), MTP on.

| Label | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| qwen4-sushi | **12/14** | 23 | 378.6 s | **31.55** |

Fastest pass on this box. Misses `task_09` and `task_14` are real assertion
failures on all four attempts. llm-benchmark: **717/810** @ 121.9 min, 21.1
answer tok/s — highest full-suite score here.

### 2026-12-27 pass — Qwen4-35B-A3B on Splash 1.9.2 (M4 Mac mini 24 GB) — 13/14

See [the dated results](results/RESULTS-2026-12-27-qwen4-splash.md).
`splash serve` with UD-Q4_K_M (36 GB) + DFlash2 draft, 1M ctx, thinking on.

| Label | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| qwen4-splash | **13/14** | 27 | 539.8 s | **41.53** |

Fastest pass on this box: 41.53 s/chal vs 143.56 for Neutrino-2 and 720.08 for
Cascade thinking on. Sole miss `task_11` is a real assertion failure (1 failed /
12 passed on all four attempts), not truncation. llm-benchmark: 697/810 @
187.3 min, 14.1 answer tok/s — best full-suite score recorded here.

### 2026-12-26 pass — Neutrino-2 (Fermion Research, 4.8 GB) — 14/14 thinking on

See [the dated results](results/RESULTS-2026-12-26-neutrino2.md).
`fermion serve neutrino-2`, 5.47 GB resident + 303 MB Fermion-KV at 32K.

| Mode | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| thinking off (`max_tokens` 4096) | 9/14 | 36 | 1,461.0 s | 162.34 |
| thinking on (`max_tokens` 8192) | **14/14** | 26 | 2,009.8 s | **143.56** |

Clean sweep with thinking on. Thinking-off's 9/14 is not just a token-cap
artefact: a control run on the five misses at `max_tokens: 8192` recovers only
`task_13`, leaving `task_09`/`task_14` still collection-erroring and
`task_02`/`task_11` failing on real assertions — effectively 10/14 with a
generous cap. Against the Cascade bracket run the same day (8/14 off @ 98.06,
9/14 on @ 720.08), Neutrino gains five solves from thinking while getting
faster per challenge.

### 2026-12-26 pass — Qwen4-35B-A3B Compact (Strata, P104-100 8 GB, thinking off)

Qwen4-35B-A3B Compact (Strata 0.2.36, CUDA 12 engine 0.1.94) on an NVIDIA
P104-100 8 GB (GP104 mining card, sm_61, PCIe Gen1 x1). Thinking off, 32K
context, pictures off. See [dated results](results/RESULTS-2026-12-26-qwen4-p104.md).

| Model | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| Qwen4-35B-A3B Compact (Strata, P104-100 8 GB) | 11/14 | 26 | 1,184.1 s | **107.64** |

Same model/settings on the previous GTX 1080 Ti 11 GB card scored 14/14 at
35.89 s/chal. Here the 8 GB card keeps fewer experts in VRAM and the PCH x1
slot caps PCIe at Gen1 x1 (0.2 GB/s measured); this single run missed
`task_03` (all 7 hidden tests failed on all 4 attempts), `task_09` (3/9) and
`task_14` (1/12 after attempt 2). All misses are assertion failures, not
token-cap truncations.

llm-benchmark full-suite (81 prompts): **647/810 @ 94.4 min** (17.2 tok/s) —
AIME 16/20, GPQA 13/20, MMLU-Pro 15/20, quality 207/210.

## Model comparison (10 tasks, 4 attempts, s/challenge)
| Model | Solved | s/chal |
|---|---|---|
| v100 qwen27b (thinking, budget 768) | 10/10 | 5.29 |
| GPT-6 Luna (cloud) | 10/10 | 8.04 |
| v100 qwen27b (no-think) | 8/10 | 9.83 |
| Jundot Qwen3.6-35B oQ4e (local) | 9/10 | 12.25 |
| Qwen3.6-35B-A3B UD-Q3_K_M (local, 3060 rig, RustingStrata 1.4.1, thinking budget 768) | 8/10 | 25.17 |
| DeepSeek v4.1 Flash (cloud) | 9/10 | 29.64 |
| Gemma-4-26B QAT (local) | 9/10 | 34.86 |
| Inkling-2-Mini oQ4e (local, omlx 0.8.4) | 10/10 | 45.51 |
| v100 qwen27b (full think) | 10/10 | 165.85 |

### 2026-12-24 pass — OXIL v0.2.10 Mistral 5 Nano 95B Q2.5-FITQ-MTP

See [the dated results](results/RESULTS-2026-12-24.md). One run per mode on the
14-task battery; this repeat scored 13/14 in both modes.

| Mode | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| thinking off | 13/14 | 22 | 160.7 s | **12.36** |
| thinking on | 13/14 | 18 | 1,037.7 s | 79.82 |

### 2026-12-21 pass — OXIL Mistral 5 Nano 95B Q2.5-FITQ-MTP (thinking off)

First **14/14** recorded on the 14-task battery. See
`results/RESULTS-2026-12-21.md`.

| Model | Hardware | Think | Solved | s/chal |
|---|---|---|---|---|
| OXIL 0.2.1 Mistral 5 Nano 95B Q2.5-FITQ | M1 Ultra 64GB | off | **14/14** | **14.36** |
| Qwen4-35B-A3B oQ6e MTP d2 (oMLX) | M1 Ultra 64GB | off | 13/14 | 12.23 |
| OXIL 0.2.1 Mistral 5 Nano 95B Q2.5-FITQ | M1 Ultra 64GB | on | 11/14 | 206.56 |

### 2026-12-21 pass — OXIL Swift-Qwen4-35B-A3B MLX-4bit + DFlash2

See `results/RESULTS-2026-12-21-swift-qwen4.md`. Thinking-on is the extra
solve (task_02); both miss 09/11/13/14. Speed lane, not a quality lane —
behind Mistral 14/14 @ 14.36 and oQ6e 13/14 @ 12.23.

| Model | Hardware | Think | Solved | s/chal |
|---|---|---|---|---|
| OXIL 0.2.1 Swift-Qwen4-35B MLX-4bit | M1 Ultra 64GB | off | 9/14 | **30.26** |
| OXIL 0.2.1 Swift-Qwen4-35B MLX-4bit | M1 Ultra 64GB | on | **10/14** | 76.83 |

### 2026-11-28 pass (warm-up + SM clock pinned at 1380 MHz)

Every run was preceded by a 3 × 256-token warm-up with the V100 SM clock pinned (`nvidia-smi -lgc 1380`). Unpinned, this card can sit at ~1042 MHz with no throttle flag and read 25–35% slow. Both RTX 3060 models share one 12 GB card.

| Model | Hardware | Think | Solved | s/chal |
|---|---|---|---|---|
| Qwen3.8-27B (ninfer) | V100 32GB | off | 10/10 | **6.07** |
| Qwen3.8-Flash-Next Q2_0 (Strata) | V100 32GB | off | 9/10 | 7.89 |
| Qwen3.8-27B (Lapilli) | V100 32GB | off | 8/10 | 9.02 |
| Qwen3.6-35B-A3B oQ4e MTP d2 | M1 Ultra 64GB | off | 8/10 | 9.48 |
| Qwen3.6-35B-A3B (ninfer) | V100 32GB | off | 8/10 | 15.44 |
| Qwen3.6-35B-A3B | RTX 3060 12GB | off | 8/10 | 17.92 |
| Inkling 2 Mini (Lapilli) | V100 32GB | always on | 10/10 | 18.57 |
| Ternary-Bonsai-2.5-27B | RTX 3060 12GB | off (disabled) | 8/10 | 30.12 |
| Inkling 2 Mini (ninfer) | V100 32GB | always on | 9/10 | 82.27 |

All non-Inkling rows send `enable_thinking: false` (+ `chat_template_kwargs`); Bonsai reasons by default and is disabled per request. Inkling cannot switch reasoning off, so its wall includes a reasoning floor. An earlier same-day pass with `reasoning_effort: "low"` on the V100 27B measured 10/10 @ 16.44 (ninfer) and 10/10 @ 24.71 s/chal (Lapilli).

`task_09` failed in 6 of 8 runs this pass. Full tables, incl. llm-benchmark, in `results/RESULTS-2026-11-28.md`.

Full-suite quality numbers (81 prompts / 810 points) for the same hardware are published in the `lprokopets/llm-benchmark` README (2026-11-29 pass). That pass ran the V100 with a 190 W power cap to hold HBM ≤ 80 °C; agentbench rows above were taken at the stock 250 W limit.

## 2026-12-04 pass — Qwen4-35B-A3B family (14 tasks)

Local champion run. Mac Studio M1 Ultra 64 GB, oMLX 0.8.5, MTP d2, thinking off,
n-gram/PLE table SSD-offloaded to the external drive.

| Model | Solved | Wall | s/chal |
|---|---|---|---|
| Qwen4-35B-A3B oQ6e-mtp | 13/14 | 159 s | **12.23** |
| Qwen4-35B-A3B oQ4e-mtp | 13/14 | 185 s | 14.24 |
| GPT-6 Luna (cloud, 11-29 pass) | 14/14 | 127 s | 9.08 |

llm-benchmark full-suite: oQ6e 710/810 @ 24.1 min (73.1 tok/s), oQ4e 660/810
@ 23.3 min — vs Jundot Qwen3.6 736/810 @ 40.8 min. The 6.9-bit oQ6e recovers
the oQ4e reasoning losses at identical speed. Full tables:
`results/RESULTS-2026-12-04.md`.

## 2026-12-20 pass — Qwen4-35B-A3B Compact (Strata, GTX 1080 Ti)

GTX 1080 Ti 11 GB (Pascal, sm_61), Strata Terminal 0.2.36, CUDA 12 engine,
Qwen4-35B-A3B Compact, 32K context, thinking off, temperature 0.2 (harness
defaults). Single run, stock clocks.

| Model | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| Qwen4-35B-A3B Compact (Strata) | 14/14 | 27 | 502 s | **35.89** |

Per-task walls: task_01 19.08 s, task_02 36.11 s, task_03 23.85 s,
task_04 9.95 s, task_05 7.72 s, task_06 51.77 s, task_07 17.24 s,
task_08 10.27 s, task_09 40.61 s, task_10 17.38 s, task_11 49.56 s,
task_12 12.82 s, task_13 33.32 s, task_14 172.73 s.

llm-benchmark full-suite: 618/810 @ 46.1 min (34.7 tok/s); AIME 15/20,
GPQA 12/20, MMLU-Pro 14/20, quality 208/210. Rescored 2026-12-21 after fixing
`score_widgets` to accept the `widgets` response's markdown phrasing
("The answer is **5 minutes**.").

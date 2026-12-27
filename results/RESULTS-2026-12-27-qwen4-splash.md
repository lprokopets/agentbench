# agentbench — 2026-12-27 — Qwen4-35B-A3B on Splash 1.9.2 (M4 Mac mini 24 GB)

Model: `unsloth/Qwen4-35B-A3B-GGUF:UD-Q4_K_M` (35B-A3B MoE, Q4_K_M) served by
**Splash 1.9.2** (incoai) with its DFlash2 draft, 1M context, vision on,
thinking on (model default), no `--thinking-token-budget`.

Server: `splash serve --model unsloth/Qwen4-35B-A3B-GGUF:UD-Q4_K_M \
  --model-dir ~/models/qwen4-splash/UD-Q4_K_M \
  --mmproj ~/models/qwen4-splash/mmproj-BF16.gguf --host 100.76.50.111 --port 8000`

## Result

| Label | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| qwen4-splash | **13/14** | 27 | 539.8 s | **41.53** |

Raw: `results/qwen4-splash.json`.

## Read

* **Fastest agentbench pass recorded on this box.** 41.53 s/chal against
  143.56 s/chal for Neutrino-2 (14/14) and 720.08 s/chal for Cascade oQ2.7e
  thinking on. The 14 challenges finished in 9 minutes total, versus 33.5 min
  for Neutrino-2.
* One miss: `task_11`, 1 failed / 12 passed on all four attempts — a real
  assertion failure, not a truncation. Same task Neutrino-2 solved at 143.56
  s/chal.
* Thinking stays short here (most gen walls 5–25 s); the one long one is
  `task_09` attempt 3 at 140.42 s.
* This is the same model whose **llm-benchmark** full suite scored **697/810**
  (187.3 min, 14.1 answer tok/s) — see that repo, 2026-12-27 section.

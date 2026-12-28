# agentbench — 2026-12-27 — Qwen4-35B-A3B on Sushi 1.11.2 (M4 Mac mini 24 GB)

Model: `beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw` (Sushi Trellis Quant, 3 bits/weight)
served by **Sushi 1.11.2** (Zig, native Metal, no MLX), MTP on, 8-bit KV, 32K ctx.

Server: `sushi serve --model ~/.sushi/models/beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw \
  --mtp --kv-quant 8 --mtp-head-kv-quant --qwen-gdn 16 --ctx-size 32768 \
  --max-tokens 16000 --prefix-cache-disk 20GB --temp 1 --host 100.76.50.111 --port 8000`

## Result

| Label | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| qwen4-sushi | **12/14** | 23 | 378.6 s | **31.55** |

Raw: `results/qwen4-sushi.json`.

## Read

* **Fastest agentbench pass on this box so far**: 31.55 s/chal vs Splash's 41.53
  (13/14) and Neutrino-2's 143.56 (14/14).
* Two misses, both real assertion failures across all four attempts, not
  truncation: `task_09` (1 failed / 8 passed every time) and `task_14`
  (3 failed / 9 passed every time).
* Same pack's llm-benchmark full suite: **717/810** in 121.9 min at 21.1
  answer tok/s — the highest full-suite score recorded on this box.
* Probe speed on this server: 54 tok/s (250-token code completion), 39.6 tok/s
  short arithmetic, `37*24−89` = 799.

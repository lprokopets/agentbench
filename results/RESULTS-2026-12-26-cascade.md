# 2026-12-26 — Nemotron-Cascade-3-30B-A3B oQ2.7e (oMLX, M4 Mac mini 24 GB)

Model: `Techguardai/Nemotron-Cascade-3-30B-A3B-oQ2.7e-Cyber-TG-16G-MLX` served by
oMLX 0.8.9 on `http://100.76.50.111:8000/v1`.

- 12.99 GB pack, 12.61 GB resident on load, RSS 12.75–12.88 GB
- hybrid `nemotron_h` (Mamba-2 + MoE + attention), 52 layers, 6 attention layers,
  2 KV heads × 128 head_dim → 384 KB per 64-token block (6 KB/token)
- 128 routed experts + 1 shared, 6 active; 30B total / ~3B active
- native MTP-free; decode 29–35 tok/s plain, 6–22 tok/s while emitting thinking tokens

## agentbench — 14-task exec-verified battery

| Mode | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| thinking off | 8/14 | 34 | 784.5 s | **98.06** |
| thinking on | 9/14 | 31 | 6,480.8 s | 720.08 |

Thinking buys **one extra solve for 8.3× the wall clock**. Tasks 02/09/11/13
fail in thinking mode with `1 error` at test collection, not with assertion
failures: the reply exhausts `max_tokens: 8192` while still inside the thinking
block and the code block arrives truncated, so pytest cannot even import the
module. Thinking-off fails those same tasks on real assertions instead.

Run: `harness.py --model Nemotron-Cascade-3-30B-A3B-oQ2.7e-TG-16G --base-url http://100.76.50.111:8000 --label cascade-30b-oq2.7e-nothink`

| Task | Solved | Attempts | Wall (s) | Last pytest |
|---|---|---|---|---|
| task_01 round | yes | 1 | 3.1 | 9 passed |
| task_02 csvparser | no | 4 | 48.7 | 11 failed, 1 passed |
| task_03 scheduler | yes | 3 | 13.2 | 7 passed |
| task_04 ratelimit | yes | 1 | 13.5 | 8 passed |
| task_05 retry | yes | 1 | 5.5 | 5 passed |
| task_06 rolling | yes | 1 | 10.4 | 6 passed |
| task_07 report | no | 4 | 24.5 | 2 failed, 3 passed |
| task_08 keystore | yes | 1 | 9.2 | 7 passed |
| task_09 trunc | no | 4 | 93.9 | 2 failed, 7 passed |
| task_10 migrate | yes | 1 | 8.1 | 8 passed |
| task_11 plog | no | 4 | 106.0 | 1 failed, 12 passed |
| task_12 crdt | yes | 1 | 12.4 | 12 passed |
| task_13 alloc | no | 4 | 226.8 | 2 failed, 11 passed |
| task_14 gmatch | no | 4 | 209.2 | 5 failed, 7 passed |

### thinking on (`--extra '{"enable_thinking": true, "max_tokens": 8192}'`)

| Task | Solved | Attempts | Wall (s) | Last pytest |
|---|---|---|---|---|
| task_01 round | yes | 1 | 31.9 | 9 passed |
| task_02 csvparser | no | 4 | 897.3 | 1 error (truncated reply) |
| task_03 scheduler | yes | 1 | 54.7 | 7 passed |
| task_04 ratelimit | yes | 1 | 31.0 | 8 passed |
| task_05 retry | yes | 1 | 29.3 | 5 passed |
| task_06 rolling | yes | 1 | 21.1 | 6 passed |
| task_07 report | yes | 1 | 20.0 | 5 passed |
| task_08 keystore | yes | 2 | 43.7 | 7 passed |
| task_09 trunc | no | 4 | 1,195.7 | 1 error (truncated reply) |
| task_10 migrate | yes | 1 | 243.2 | 8 passed |
| task_11 plog | no | 4 | 1,216.8 | 1 error (truncated reply) |
| task_12 crdt | yes | 2 | 291.7 | 12 passed |
| task_13 alloc | no | 4 | 1,205.1 | 1 error (truncated reply) |
| task_14 gmatch | no | 4 | 1,199.4 | 11 failed, 1 passed |

Note the inversion vs thinking-off: `task_07 report` goes from a 4-attempt miss
to a 1-attempt solve, while four tasks that failed on assertions now fail on
truncation instead.

Failure shape: five of six misses fail on the **last** hidden test after the
first attempt is nearly right (`1 failed, 12 passed`; `2 failed, 11 passed`).
Only task_02 is a structural miss. Attempts do not converge — the repair loop
repeats the same edge-case error, so extra attempts cost wall-clock without
adding solves.

## Context note

Environment prerequisite: `harness.py` runs pytest through
`~/dev/llm-benchmark/.venv/bin/python` with `--timeout=30`, which requires
**pytest and pytest-timeout** in that venv. Without them every attempt returns
"unrecognized arguments: --timeout=30" and the run scores 0/14 while looking
like a model failure. Both are now installed; `verify_tasks.sh` passes 14/14.

## llm-benchmark scorecard — same model, same endpoint

Thinking is **on by default** for this chat template in oMLX, so the 21-prompt
quality suite ran in thinking mode: **166/210**, 8.6 tok/s average, 202.9 s
average latency, 71 m wall clock.

Four prompts burned the full 16,384-token thinking budget and returned 0–1
output tokens (`haiku` 1/10, `coding_parser` 1/10, `coding_template_engine`
0/10, `coding_merge_intervals` 0/10, each ~500 s). Everything that terminated
cleanly scored 9–10: reasoning, strawberry, widgets, coding, bat_ball,
truth_liar, sql_injection, and seven of nine coding prompts.

So the model's weakness is not comprehension — it is thinking-loop control.
Same failure class as the GLM thinking models in the README's Known Issues.

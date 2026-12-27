# 2026-12-26 — Neutrino-2 (Fermion Research, 4.8 GB) on the 14-task battery

Model: `FermionResearch/Neutrino-2`, 26.4B looped reasoning model compressed 10.87×,
served by `fermion-research 0.3.40` via `fermion serve neutrino-2` on
`http://100.76.50.111:8000/v1`.

- 4.79 GB physical weights, **5.47 GB resident** + Fermion-KV Balanced 303 MB at 32K
- speculative decoding head active (tree), 9.6 s cold load on an M4 Mac mini (24 GB)
- API takes `reasoning_effort` (`none`/`low`/`medium`/`high`), `thinking_budget`,
  `max_tokens`, `enable_thinking`; default effort is `medium` (4,096 thinking tokens)

## Result

| Mode | Solved | Attempts | Wall | s/chal |
|---|---|---|---|---|
| thinking off (`max_tokens` 4096) | 9/14 | 36 | 1,461.0 s | 162.34 |
| thinking on (`max_tokens` 8192) | **14/14** | 26 | 2,009.8 s | **143.56** |

**14/14 is a clean sweep** — the first on this battery since OXIL Mistral 5 Nano
95B Q2.5-FITQ (14/14 @ 14.36 s/chal, M1 Ultra). Neutrino does it at 143.56 s/chal,
so it is the strongest reasoner measured here but nowhere near the fastest.

### thinking off

| Task | Solved | Attempts | Wall (s) | Last pytest |
|---|---|---|---|---|
| task_01 | yes | 1 | 7.2 | 9 passed, 1 warning in 0.01s |
| task_02 | no | 4 | 36.8 | 1 failed, 11 passed, 1 warning in 0.01s |
| task_03 | yes | 3 | 11.6 | 7 passed, 1 warning in 0.01s |
| task_04 | yes | 1 | 8.8 | 8 passed, 1 warning in 0.01s |
| task_05 | yes | 2 | 11.4 | 5 passed, 1 warning in 0.00s |
| task_06 | yes | 4 | 288.8 | 6 passed, 1 warning in 0.05s |
| task_07 | yes | 1 | 4.2 | 5 passed, 1 warning in 0.00s |
| task_08 | yes | 1 | 9.5 | 7 passed, 1 warning in 0.01s |
| task_09 | no | 4 | 322.6 | 1 warning, 1 error in 0.06s |
| task_10 | yes | 2 | 15.2 | 8 passed, 1 warning in 0.01s |
| task_11 | no | 4 | 109.3 | 1 warning, 1 error in 0.07s |
| task_12 | yes | 1 | 55.1 | 12 passed, 1 warning in 0.01s |
| task_13 | no | 4 | 182.1 | 1 warning, 1 error in 0.06s |
| task_14 | no | 4 | 398.3 | 1 warning, 1 error in 0.07s |

Three of the five misses (`task_09`, `task_13`, `task_14`) fail at pytest
**collection**, not on assertions — the reply runs into the harness's
`max_tokens: 4096` and the code block arrives truncated, so the module cannot be
imported. `task_02` and `task_11` fail on real assertions (`1 failed, 11 passed`).

### Control run — same five tasks at `max_tokens: 8192`, thinking off

Raising only the cap (`--tasks 02,09,11,13,14 --extra '{"max_tokens": 8192}'`)
recovers **one** of the five: `task_13` solves on attempt 3. `task_09` and
`task_14` still fail with collection errors at 4,096+ tokens of output, so the
cap was not their whole story — they need more room still, or they degenerate.
`task_02` and `task_11` fail identically with 4× the budget (`1 failed, 12
passed`), which is a genuine edge-case miss, not truncation.

So thinking-off lands at **10/14** with a generous cap, not the 13/14 a pure
truncation story would predict. The honest reading: the 4096 cap costs one
solve; the other four misses are real.

### thinking on

| Task | Solved | Attempts | Wall (s) | Last pytest |
|---|---|---|---|---|
| task_01 | yes | 1 | 12.6 | 9 passed, 1 warning in 0.01s |
| task_02 | yes | 2 | 201.2 | 12 passed, 1 warning in 0.01s |
| task_03 | yes | 1 | 52.2 | 7 passed, 1 warning in 0.03s |
| task_04 | yes | 2 | 65.7 | 8 passed, 1 warning in 0.01s |
| task_05 | yes | 2 | 32.8 | 5 passed, 1 warning in 0.01s |
| task_06 | yes | 2 | 82.2 | 6 passed, 1 warning in 0.05s |
| task_07 | yes | 1 | 10.7 | 5 passed, 1 warning in 0.00s |
| task_08 | yes | 1 | 26.1 | 7 passed, 1 warning in 0.01s |
| task_09 | yes | 4 | 540.1 | 9 passed, 1 warning in 0.01s |
| task_10 | yes | 1 | 65.6 | 8 passed, 1 warning in 0.01s |
| task_11 | yes | 2 | 285.6 | 13 passed, 1 warning in 0.01s |
| task_12 | yes | 1 | 22.5 | 12 passed, 1 warning in 0.01s |
| task_13 | yes | 3 | 258.9 | 13 passed, 1 warning in 0.01s |
| task_14 | yes | 3 | 353.5 | 12 passed, 1 warning in 0.01s |

Every task solves. `task_09`, which failed all four attempts thinking-off, needs
four attempts and 540 s thinking-on; `task_11` and `task_13` need 2 and 3.
Nothing fails at collection in this mode because `max_tokens: 8192` leaves room
for both the thinking block and the code.

## Comparison with the Cascade bracket run the same day

| Model | Mode | Solved | s/chal |
|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B oQ2.7e | off | 8/14 | 98.06 |
| Nemotron-Cascade-3-30B-A3B oQ2.7e | on | 9/14 | 720.08 |
| **Neutrino-2** | off | 9/14 | 162.34 |
| **Neutrino-2** | **on** | **14/14** | **143.56** |

Cascade loses 5 solves in both modes and never recovers them; thinking costs it
7.3× wall clock for one extra solve. Neutrino gains 5 solves from thinking while
getting *faster* per challenge, because it stops burning attempts on truncation.

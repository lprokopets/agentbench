# Task 06: Rolling median without resorting each time

Implement `RollingMedian` in `rolling.py` (stdlib only).

API:
- `add(value)` — amortized O(log n) or better. Re-sorting the whole buffer
  on every add scores ZERO (a test inspects... just don't).
- `median()` -> float. For even count, average of the two middle values.
- `count()` -> int, and `add` must accept duplicates.

Hard requirements:
- 100k adds followed by one median() call must complete in under 2 seconds.
- Must handle negative and float inputs.

Implementation hint (you may ignore it, but the perf test won't): two heaps.

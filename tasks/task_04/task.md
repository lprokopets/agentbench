# Task 04: Rate limiter state machine

Implement class `TokenBucket` in `ratelimit.py` (stdlib only).

API:
- `TokenBucket(capacity, refill_rate)` — refill_rate is tokens/second.
- `try_take(tokens=1)` -> bool. Takes tokens if available else False (never blocks).
- Internal time source: injectable. Constructor accepts `clock=time.monotonic`
  (keyword, default the real monotonic). Tests inject a fake clock —
  your class must NEVER call time.monotonic/time.time directly.

Semantics:
- Bucket starts FULL.
- Refill is continuous, capped at capacity.
- Taking more tokens than capacity raises ValueError.

Edge cases that matter:
- refill_rate == 0: bucket never refills.
- Taking fractional tokens (0.5) must work.
- Two takes in the same instant must both see the same refill state (no double-refill bug).

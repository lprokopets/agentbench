# Task 08: The idempotency key store (state + API trap)

Implement `Keystore` in `keystore.py` (stdlib only).

API and rules:
- `put(key, value)` -> sets and returns a monotonically increasing integer
  `seq` (first put = 1). Puts to an EXISTING key reuse... no wait:
  same key again gets a NEW seq, and `get(key)` returns a tuple
  `(value, seq)` of the LATEST write.
- `put_if_absent(key, value)` -> like put but does nothing (returns the
  existing seq) if key exists.
- `get(key)` -> `(value, seq)` or None.
- `cas(key, value, expected_seq)` -> bool. Compare-and-set: succeeds and
  bumps seq only if current seq == expected_seq; else False, no change.
- `snapshot()` -> dict copy of everything (safe to mutate by caller).
- ALL operations must be atomic under threading (tests hammer it from
  8 threads). Use exactly one lock for everything.

Trap: the obvious `if key in dict` check in put_if_absent followed by a
separate assignment is NOT atomic. Prove yours is.

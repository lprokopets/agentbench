Implement `allocate(amount_cents, weights, n=None)` in `alloc.py`
(stdlib only, exact integer/decimal arithmetic — NO floats).

Splits `amount_cents` (int, may be NEGATIVE) among `weights`
(a list of non-negative ints or Decimals) proportionally, using the
largest-remainder method, and returns a list of ints of the same length
as weights whose sum is EXACTLY `amount_cents`.

Rules:
- `n` is an optional override for how many entries of `weights` to use
  (default: all). If `n` is given, use `weights[:n]` and return a list
  of length `n`.
- Each share's magnitude must be as close as possible to the exact
  proportional value; ties in remainder break toward the EARLIER entry.
- Never raise on: empty weights with amount 0 (return []), negative
  amount (allocate the negative magnitudes the same way), zero total
  weight with nonzero amount (all weight to index 0? NO — return
  None), zero total weight with zero amount (return list of zeros).
- Any negative weight or non-integer-ish weight → return None.
- amount_cents must be an int; if not (e.g. float or str) → None.

Examples (tests are the source of truth):
- allocate(100, [1, 1, 1]) == [34, 33, 33]   (100/3: 33.33 each; two
  largest remainders get 34 — tie between all three, earlier indices win)
- allocate(100, [50, 30, 20]) == [50, 30, 20]
- allocate(100, [1, 1, 1, 1]) == [25, 25, 25, 25]
- allocate(-100, [1, 1, 1]) == [-34, -33, -33]
- allocate(7, [3, 2, 2]) == [3, 2, 2]
- allocate(6, [3, 2, 2]) == [2, 2, 2]  # exact: 2.57, 1.71, 1.71 → floors
  2,1,1 (sum 4); the two largest remainders (.71, .71) each get +1 → [2,2,2]
  (tie between entries 1 and 2 does not matter here — both get a unit)
- allocate(0, [1, 2]) == [0, 0]
- allocate(5, []) == None;  allocate(0, []) == []
- allocate(10, [0, 0]) == None  (zero total weight, nonzero amount)
- allocate(0, [0, 0]) == [0, 0]
- allocate(10, [1, -1]) == None
- allocate(10, [1, "x"]) == None
- allocate(10.0, [1]) == None
- allocate(100, [1,1,1], n=2) == [50, 50]

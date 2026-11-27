# Task 01: Rounding ledger

Implement `split_bill(total_cents, people)` in `ledger.py`.

Rules:
- Returns a list of integers (length == people); amounts sum EXACTLY to total_cents.
- Each amount differs from any other by at most 1 cent.
- Amounts must be as fair as possible: the largest amounts go to the
  LOWEST-indexed positions.
- people may be 0 → return []. total_cents may be negative.

Do NOT use floats anywhere. Do not use round() on a division result.

Example: split_bill(1005, 4) == [252, 251, 251, 251]
split_bill(-7, 3) == [-2, -2, -3]

Write ONLY ledger.py. Keep it dependency-free.

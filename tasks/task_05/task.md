# Task 05: Repair the retry decorator (buggy-code repair)

`retry.py` below is broken in three ways. Fix it; keep the interface.

Intended behavior:
- `@retry(times=3, delays=(1, 2, 4))` retries a failing function up to
  `times` EXTRA attempts, sleeping delays[i % len(delays)] seconds between
  attempts (sleep must come from the injected `sleeper` so tests run instantly —
  do NOT import time.sleep directly in the retry path).
- If the function eventually succeeds, return its value.
- If all attempts fail, re-raise the LAST exception.
- The wrapped function must expose the original function's `__name__`.

The current code:
```python
def retry(times=3, delays=(1, 2, 4), sleeper=None):
    def deco(fn):
        def wrapper(*a, **k):
            try:
                return fn(*a, **k)
            except Exception as e:
                for i in range(times):
                    sleeper(0)
                    return fn(*a, **k)
        return wrapper
    return deco
```
(You may assume sleeper is always provided in tests; keep it optional with
a default of time.sleep at decoration time.)

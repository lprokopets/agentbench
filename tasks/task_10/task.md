# Task 10: The flaky migration (agentic repair loop)

`migrate.py` contains `run_migration(ops)` — apply a list of operations to a
fresh dict store. It has a subtle transactional bug.

Intended behavior:
- Apply ops in order; each op is ("set", k, v), ("del", k) or ("incr", k, amt).
- If ANY op fails (del of missing key, incr of non-int), the store must be
  left EXACTLY as before run_migration was called (all-or-nothing), and a
  MigrationError must be raised.
- "incr" on missing key creates it starting from 0 then adds amt.
- Value of "set" may be any type; "incr" must raise MigrationError if the
  existing value is not an int.

The current code (broken — no rollback):
```python
class MigrationError(Exception):
    pass

def run_migration(ops):
    store = _STORE
    for op in ops:
        kind = op[0]
        if kind == "set":
            store[op[1]] = op[2]
        elif kind == "del":
            del store[op[1]]          # KeyError leaks, no rollback
        elif kind == "incr":
            store[op[1]] = store.get(op[1], 0) + op[2]
        else:
            raise MigrationError("unknown op")
    return store
```
Keep `_STORE` as the module-level dict the tests seed. Fix minimally.

class MigrationError(Exception):
    pass

_STORE = {}

def run_migration(ops):
    snapshot = dict(_STORE)
    try:
        for op in ops:
            kind = op[0]
            if kind == "set":
                _STORE[op[1]] = op[2]
            elif kind == "del":
                if op[1] not in _STORE:
                    raise MigrationError(f"missing key {op[1]}")
                del _STORE[op[1]]
            elif kind == "incr":
                cur = _STORE.get(op[1], 0)
                if not isinstance(cur, int) or isinstance(cur, bool):
                    raise MigrationError(f"cannot incr {op[1]!r}")
                _STORE[op[1]] = cur + op[2]
            else:
                raise MigrationError("unknown op")
        return _STORE
    except MigrationError:
        _STORE.clear()
        _STORE.update(snapshot)
        raise

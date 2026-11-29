def _ids(S, elem):
    return S.get(elem, set())


def add(S, elem, replica):
    try:
        ids = S.get(elem)
        if ids is None:
            S[elem] = {replica}
        else:
            ids.add(replica)
    except TypeError:
        pass


def merge(a, b):
    out = {k: set(v) for k, v in a.items()}
    for k, v in b.items():
        cur = out.get(k)
        if cur is None:
            out[k] = set(v)
        else:
            cur |= set(v)
    return out


def contains(S, elem):
    try:
        return bool(S.get(elem))
    except Exception:
        return False


def remove(S, elem, replica):
    ids = S.get(elem)
    if not ids:
        return
    if replica in ids:
        ids.discard(replica)
    # element key kept with possibly-empty set; contains() handles falsy

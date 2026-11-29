from decimal import Decimal


def allocate(amount_cents, weights, n=None):
    if not isinstance(amount_cents, int) or isinstance(amount_cents, bool):
        return None
    if n is not None:
        if not isinstance(n, int) or n < 0:
            return None
        weights = weights[:n]
    if len(weights) == 0:
        return [] if amount_cents == 0 else None
    total_w = Decimal(0)
    ws = []
    for w in weights:
        if isinstance(w, bool) or not isinstance(w, (int, Decimal)):
            return None
        if w < 0:
            return None
        ws.append(Decimal(w))
        total_w += Decimal(w)
    if total_w == 0:
        if amount_cents == 0:
            return [0] * len(ws)
        return None
    amount = Decimal(amount_cents)
    sign = 1 if amount >= 0 else -1
    mag = abs(amount)
    # exact proportional magnitudes
    exacts = [mag * w / total_w for w in ws]
    floors = [int(e.to_integral_value(rounding="ROUND_FLOOR")) for e in exacts]
    base = sum(floors)
    leftover = int(mag) - base
    # remainders, descending; ties -> earlier index
    order = sorted(range(len(ws)), key=lambda i: (-(exacts[i] - floors[i]), i))
    out = [sign * f for f in floors]
    for k in range(leftover):
        out[order[k]] += sign
    return out

def summarize(events):
    out = {}
    for e in events:
        user = e["user"]
        kinds = out.setdefault(user, {})
        kinds[e["kind"]] = kinds.get(e["kind"], 0) + e["ms"]
    return out

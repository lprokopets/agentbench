from unicodedata import combining

def truncate(s, limit):
    if limit <= 0 or not s:
        return ""
    # Build clusters: base char + trailing combining marks; ZWJ joins the
    # next base (and its marks) into the same cluster.
    clusters = []
    i, n = 0, len(s)
    while i < n:
        j = i + 1
        prev_zwj = False
        while j < n:
            c = s[j]
            if combining(c) != 0:
                j += 1; prev_zwj = False
            elif c == "\u200D":
                j += 1; prev_zwj = True
            elif prev_zwj:
                j += 1; prev_zwj = False
            else:
                break
        clusters.append(s[i:j])
        i = j
    out = []
    used = 0
    for cl in clusters:
        cost = sum(1 for ch in cl if combining(ch) == 0 and ch != "\u200D")
        if used + cost > limit:
            break
        out.append(cl)
        used += cost
        if used >= limit:
            break
    return "".join(out)

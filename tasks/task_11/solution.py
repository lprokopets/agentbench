import re

def parse_log(line, spec):
    try:
        level, srcs, fmt = spec.split("|")
        allow = {s for s in srcs.split(",") if s}
        fields = fmt.split() if fmt.strip() else []
        if not line or not level:
            return None
        toks = line.split(" ")
        if toks[0] != level:
            return None
        if len(toks) < 2:
            return None
        tag = toks[1]
        if tag not in allow or "=" in tag:
            return None
        rest = " ".join(toks[2:]).strip()
        # parse key=value pairs respecting quoted values
        pairs = []
        was_quoted = []
        i = 0
        n = len(rest)
        while i < n:
            # skip spaces
            while i < n and rest[i] == " ":
                i += 1
            if i >= n:
                break
            m = re.match(r"([^\s=]+)=", rest[i:])
            if not m:
                return None
            key = m.group(1)
            i += m.end()
            if i < n and rest[i] == '"':
                j = rest.find('"', i + 1)
                if j == -1:
                    return None
                val = rest[i + 1:j]
                if '"' in val:
                    return None
                i = j + 1
                was_quoted.append(True)
            else:
                j = i
                while j < n and rest[j] != " ":
                    j += 1
                val = rest[i:j]
                if '"' in val:
                    return None
                i = j
                was_quoted.append(False)
            pairs.append((key, val))
        if len(pairs) != len(fields):
            return None
        out = []
        for (k, v), f, q in zip(pairs, fields, was_quoted):
            if f == "int":
                if not re.fullmatch(r"-?\d+", v):
                    return None
                v = int(v)
            elif f == "word":
                if not v or " " in v or "=" in v or '"' in v:
                    return None
            elif f == "quoted":
                if not q:
                    return None
            elif f == "path":
                if not v.startswith("/"):
                    return None
            else:
                return None
            out.append((k, v))
        return {"level": level, "tag": tag, "fields": out}
    except Exception:
        return None

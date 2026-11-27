def parse_csv(text):
    rows, row, field = [], [], []
    in_q = False
    at_start = True  # at start of a field (no chars consumed yet)
    started = False  # any field explicitly opened/closed
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if in_q:
            if c == '"':
                if i + 1 < n and text[i+1] == '"':
                    field.append('"'); started = True; i += 2; continue
                in_q = False; started = True; i += 1; continue
            field.append(c); i += 1; continue
        if c == '"' and at_start:
            in_q = True; at_start = False; started = True; i += 1; continue
        if c == ',':
            row.append(''.join(field)); field = []; at_start = True; i += 1; continue
        if c == '\n':
            row.append(''.join(field)); field = []
            rows.append(row); row = []; at_start = True; i += 1; continue
        field.append(c); at_start = False; i += 1
    if field or row or started:
        row.append(''.join(field)); rows.append(row)
    return rows

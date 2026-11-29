Implement `parse_log(line, spec)` in `plog.py` (stdlib only).

Input: one log line string, and a `spec` string in the format
`"LEVEL|src1,src2|fmt"`.
`LEVEL` is one of `INFO|WARN|ERROR`. `src1,src2` is a comma-separated
allowlist of source tags (alnum). `fmt` is a space-separated sequence of
field parsers: `int`, `word`, `quoted`, `path`.

A line looks like:
`LEVEL <tag> key=value key=value ...`

- The first token must equal `LEVEL`.
- The second token (`tag`) must be in the allowlist.
- Then key=value pairs in the order and types given by `fmt`
  (fields come in order; `key` names are arbitrary and must be captured).
- `int`: optional `-`, digits only. `word`: non-space, no `=`.
  `quoted`: `"..."` with NO escaped quotes inside.
  `path`: non-space, must start with `/`.

Return a dict `{"level": L, "tag": T, "fields": [(key, value), ...]}`
or `None` for ANY malformed input (wrong level, unknown tag, missing
value, bad type, trailing tokens, unquoted value where quoted required,
garbage anywhere). Never raise — return None instead.

Examples (tests are the source of truth):
spec = "INFO|app,db|int word"
- `INFO app n=5 name=x` → level INFO, tag app, fields [("n", 5), ("name", "x")]
- `INFO web n=5` → None (tag not in allowlist)
- `INFO app n=5x name=y` → None (int bad), even if rest is fine
- `INFO app n=5` → None (missing word field)
- `INFO app n=5 name=x extra=1` → None (trailing tokens)
- `INFO app name=x n=5` → None (wrong order: int comes first in fmt)

Quoted example: spec `WARN|sys|quoted path`
- `WARN sys msg="hello world" file=/var/log` → fields [("msg","hello world"),
  ("file","/var/log")]
- `WARN sys msg=nope file=/x` → None (quoted required)
- `WARN sys msg="a"b" file=/x` → None (quotes only at ends, no inner quotes)

Strictness rules:
- Empty spec parts anywhere → treat that part as always-failing.
- The tag token must be a single word containing `=`, else None.
- Values are the raw text after `=` (for quoted: strip the two quotes).

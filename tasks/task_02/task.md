# Task 02: Quote-aware CSV parser

Implement `parse_csv(text)` in `csvparser.py` (no imports allowed).

Rules (this is NOT full RFC 4180 — follow exactly these):
- Fields separated by commas, records by newlines (`\n`). No other escapes.
- A field wrapped in double quotes may contain commas and newlines.
- Inside quotes, `""` (two double quotes) means one literal `"`.
- A quote character appearing INSIDE an unquoted field is a literal quote.
- Empty trailing field must be kept: `a,` -> `["a", ""]`.
- Empty text -> []. A record that is just `""` -> one empty-string field.
- No leading/trailing whitespace stripping.

Examples:
parse_csv('a,b,c') -> [['a','b','c']]
parse_csv('x,"y,z"') -> [['x','y,z']]
parse_csv('"say ""hi""",2') -> [['say "hi"','2']]
parse_csv('a,\n') -> [['a','']]
parse_csv('"multi\nline",b') -> [['multi\nline','b']]

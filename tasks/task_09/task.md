# Task 09: Unicode grapheme-safe truncation (edge-case hell)

Implement `truncate(s, limit)` in `trunc.py` (stdlib only).

Rules:
- Return at most `limit` CHARACTERS (Python str code points), never cutting
  a combining sequence apart from its base char, and never splitting an
  emoji formed by ZWJ sequences if avoiding it is possible.
- If `limit <= 0` return "".
- Never raise on weird input (lone surrogates etc. — just don't crash).

Precise spec (tests are the source of truth):
1. "café" made as "cafe\u0301" with limit 4 must return the WHOLE thing
   (base + combining accent stay together even though that's 5 code points —
   you may exceed limit by keeping combining marks attached; never exceed
   limit by more than the length of the trailing combining run).
2. ASCII-only strings truncate exactly at limit.
3. A ZWJ emoji family "👨‍👩‍👧‍👦" (7 code points) with limit 3 must return ""
   (can't take any complete unit), with limit 7 the whole thing.
4. Surrogate pairs via astral chars count as one char in Python already.
5. truncate("", 5) == "".

Hint: unicodedata.combining(c) != 0 marks a combining char.

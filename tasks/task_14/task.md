Implement `glob_match(pattern, path)` in `gmatch.py` (stdlib only).

Match a slash-separated `path` (like `src/a/b.py`) against `pattern`.
Both are plain strings. Return True/False. Never raise (any weird
input → False). Empty pattern or empty path → False (except: pattern
"**" matches any non-empty path — still False for empty path).

Tokens in patterns:
- `*` matches any run of characters EXCLUDING `/` (may be empty)
- `?` matches exactly one char, not `/`
- `**` matches any run INCLUDING `/` (may be empty)
  - `**` must appear as its own whole path segment (e.g. `a/**/b`).
    A pattern like `a**b` is INVALID → return False for every path
    (never raise).
- `[abc]` matches one char from the set; `[!abc]` (or `[^abc]`)
  matches one char NOT in the set; ranges `[a-z]` work. `[]` or `[!]`
  alone is invalid pattern → False for every path. `[` unclosed →
  invalid → False always.
- Leading `/` in path or pattern is stripped before matching.
- Trailing `/` in path is stripped. Trailing `/` in pattern is stripped.
- Path segments can't be `.` or `..`? Actually allow them — they're
  just characters.

Examples (tests are the source of truth):
- glob_match("*.py", "a.py") → True
- glob_match("*.py", "src/a.py") → False   (star stops at /)
- glob_match("src/*.py", "src/a.py") → True
- glob_match("src/**", "src/x/y/z.py") → True
- glob_match("src/**", "src") → True       (** can be empty)
- glob_match("**/*.py", "a.py") → True
- glob_match("**/*.py", "x/y/a.py") → True
- glob_match("a/**/b", "a/b") → True       (empty middle)
- glob_match("a/**/b", "a/x/y/b") → True
- glob_match("a**b", "a/b") → False        (invalid pattern — always False)
- glob_match("?", "a") → True;  glob_match("?", "/") → False
- glob_match("[abc].txt", "b.txt") → True
- glob_match("[!abc].txt", "d.txt") → True;  ("b.txt" → False)
- glob_match("[a-c]x", "bx") → True
- glob_match("[", "x") → False  (unclosed class = invalid)
- glob_match("", "x") → False
- glob_match("/a/b", "a/b") → True (leading slashes stripped)
- glob_match("a/b/", "a/b") → True (trailing slash stripped)

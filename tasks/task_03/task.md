# Task 03: Fix the timezone bug (buggy-code repair)

The file `scheduler.py` contains a function `next_ping(ts, tz_name)` that is
WRONG in exactly two ways. Fix it; do not rewrite from scratch — keep the shape.

Intended behavior:
- `ts` is a UNIX timestamp (int/float seconds).
- Return the ISO-8601 string of that instant in timezone `tz_name`
  (an IANA name like "America/New_York"), with the UTC offset included,
  e.g. "2026-07-04T12:00:00-04:00".
- Seconds must be truncated (not rounded) — use only stdlib `datetime`.

The current code:
```python
from datetime import datetime, timezone
import time

def next_ping(ts, tz_name):
    dt = datetime.fromtimestamp(ts + time.timezone, timezone.utc)
    return dt.replace(tzinfo=timezone(tz_name)).isoformat()
```

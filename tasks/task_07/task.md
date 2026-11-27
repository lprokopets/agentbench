# Task 07: Fix the groupby disaster (buggy-code repair)

`report.py` produces a wrong summary. The bug class: itertools.groupby
requires SORTED input, and dict iteration order assumptions.

Desired behavior of `summarize(events)`:
- events: list of dicts like {"user": "a", "kind": "click", "ms": 120}
- Return a dict mapping user -> dict mapping kind -> TOTAL ms, e.g.
  {"a": {"click": 220, "scroll": 40}}
- Users with no events stay absent (no empty dicts).
- Insertion order of the result: users in order of FIRST appearance in events;
  kinds in order of first appearance for that user.

The current code (wrong):
```python
from itertools import groupby

def summarize(events):
    out = {}
    for user, grp in groupby(events, key=lambda e: e["user"]):
        out[user] = {}
        for e in grp:
            out[user][e["kind"]] = out[user].get(e["kind"], 0) + e["ms"]
    return out
```
Keep using only stdlib. Fix it with minimal changes.

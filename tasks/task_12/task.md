Implement a grow-only CRDT set in `crdt.py` (stdlib only).

State: each replica holds a dict mapping element -> set of replica_ids
that have seen (added) that element. An element is "in the set" iff at
least one replica_id has added it.

API (module-level functions operating on a state dict `S`):

- `add(S, elem, replica)`: record that `replica` added `elem`.
  Returns None. Never raises; S is mutated in place. `elem` must be
  hashable; if not, ignore the call silently.
- `merge(a, b)`: return a NEW state dict = union of both
  (for each elem, union of id-sets). `a` and `b` must NOT be mutated.
  Must not raise on empty dicts.
- `contains(S, elem)`: True iff elem present with a non-empty id-set.
  Missing elem → False. Never raises.
- `remove(S, elem, replica)`: ONLY valid if `replica` itself has added
  `elem` (it can retract its own add). If replica's id is in the id-set,
  remove it (element stays if other ids remain). Otherwise do nothing.
  Never raises.

Semantics rules (tests are the source of truth):
1. `add` is idempotent: adding twice with same replica changes nothing.
2. `merge` is commutative, associative, and idempotent.
3. `remove(S, e, r)` where r never added e → S unchanged.
4. Two replicas add the same elem; one retracts its own add → element
   still in (other id remains). Then the second retracts too → gone
   (empty id-set means not contained; you may keep or drop the key —
   `contains` must return False either way).
5. After removing, if the element key is kept with empty set, a
   subsequent `add(S, e, r)` must work (re-add) and `contains` → True.
6. merge deep-copies: mutating the result must not affect inputs.

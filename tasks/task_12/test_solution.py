import copy
import pytest
from crdt import add, merge, contains, remove


def test_add_contains():
    S = {}
    add(S, "x", "r1")
    assert contains(S, "x") is True
    assert contains(S, "y") is False


def test_idempotent():
    S = {}
    add(S, "x", "r1")
    add(S, "x", "r1")
    assert S["x"] == {"r1"}
    add(S, "x", "r2")
    assert S["x"] == {"r1", "r2"}


def test_merge_commutative():
    a, b = {}, {}
    add(a, "x", "r1")
    add(b, "x", "r2")
    add(b, "y", "r2")
    m1 = merge(a, b)
    m2 = merge(b, a)
    assert m1 == m2
    assert contains(m1, "x") and contains(m1, "y")


def test_merge_associative():
    a, b, c = {}, {}, {}
    add(a, "x", "r1")
    add(b, "x", "r2")
    add(c, "x", "r3")
    left = merge(merge(a, b), c)
    right = merge(a, merge(b, c))
    assert left == right


def test_merge_idempotent():
    a = {}
    add(a, "x", "r1")
    assert merge(a, a) == merge(a, a)


def test_merge_no_mutation():
    a, b = {}, {}
    add(a, "x", "r1")
    add(b, "y", "r2")
    snapshot_a = copy.deepcopy(a)
    snapshot_b = copy.deepcopy(b)
    m = merge(a, b)
    assert a == snapshot_a and b == snapshot_b
    # mutating result must not affect inputs
    add(m, "z", "r9")
    m["x"].add("r99")
    assert a == snapshot_a and b == snapshot_b


def test_remove_own_add_only():
    S = {}
    add(S, "x", "r1")
    remove(S, "x", "r2")  # r2 never added -> no-op
    assert contains(S, "x") is True
    remove(S, "x", "r1")
    assert contains(S, "x") is False


def test_remove_keeps_other_ids():
    S = {}
    add(S, "x", "r1")
    add(S, "x", "r2")
    remove(S, "x", "r1")
    assert contains(S, "x") is True
    remove(S, "x", "r2")
    assert contains(S, "x") is False


def test_readd_after_remove():
    S = {}
    add(S, "x", "r1")
    remove(S, "x", "r1")
    assert contains(S, "x") is False
    add(S, "x", "r1")
    assert contains(S, "x") is True


def test_unhashable_silent():
    S = {}
    add(S, ["not", "hashable"], "r1")  # must be ignored, not raise
    add(S, "ok", "r1")
    assert contains(S, "ok") is True


def test_empty_merge():
    assert merge({}, {}) == {}


def test_remove_missing():
    S = {}
    remove(S, "ghost", "r1")  # no crash
    assert contains(S, "ghost") is False

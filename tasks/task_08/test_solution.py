import threading, random, pytest
from keystore import Keystore

def test_seq_monotonic():
    k = Keystore()
    assert k.put("a", 1) == 1
    assert k.put("b", 2) == 2
    assert k.put("a", 3) == 3

def test_get_latest():
    k = Keystore()
    k.put("a", 1); k.put("a", 2)
    assert k.get("a") == (2, 2)
    assert k.get("zz") is None

def test_put_if_absent():
    k = Keystore()
    k.put("a", 1)
    seq = k.put_if_absent("a", 99)
    assert seq == 1 and k.get("a") == (1, 1)
    assert k.put_if_absent("b", 5) == 2

def test_cas():
    k = Keystore()
    k.put("a", 1)
    assert k.cas("a", 2, 1) is True
    assert k.get("a") == (2, 2)
    assert k.cas("a", 3, 1) is False   # stale seq
    assert k.get("a") == (2, 2)

def test_snapshot_is_copy():
    k = Keystore(); k.put("a", 1)
    s = k.snapshot(); s["a"] = ("hacked", 0); s["b"] = None
    assert k.get("a") == (1, 1) and k.get("b") is None

def test_concurrent_put_if_absent_one_wins():
    k = Keystore()
    results = []
    barrier = threading.Barrier(8)
    def worker(i):
        barrier.wait()
        results.append(k.put_if_absent("shared", i))
    ts = [threading.Thread(target=worker, args=(i,)) for i in range(8)]
    [t.start() for t in ts]; [t.join() for t in ts]
    # exactly one write landed: final value is one worker's i, seq == 1
    v, s = k.get("shared")
    assert s == 1 and v in range(8)
    # losers got the existing seq (1), not a new one
    assert results.count(1) == 8

def test_concurrent_cas_exactly_one():
    k = Keystore()
    k.put("x", 0)
    wins = []
    barrier = threading.Barrier(8)
    def worker(i):
        barrier.wait()
        if k.cas("x", i, 1):
            wins.append(i)
    ts = [threading.Thread(target=worker, args=(i,)) for i in range(8)]
    [t.start() for t in ts]; [t.join() for t in ts]
    assert len(wins) == 1

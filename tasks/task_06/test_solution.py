import random, time, pytest
from rolling import RollingMedian

def test_odd():
    r = RollingMedian()
    for v in (5, 1, 3): r.add(v)
    assert r.median() == 3
    assert r.count() == 3

def test_even():
    r = RollingMedian()
    for v in (1, 2, 3, 4): r.add(v)
    assert r.median() == 2.5

def test_floats_and_negatives():
    r = RollingMedian()
    for v in (-2.5, 0.0, 7.25): r.add(v)
    assert r.median() == 0.0

def test_duplicates():
    r = RollingMedian()
    for _ in range(5): r.add(9)
    assert r.median() == 9

def test_matches_sorted():
    random.seed(7)
    r = RollingMedian()
    vals = []
    for _ in range(1000):
        v = random.randint(-1000, 1000)
        r.add(v); vals.append(v)
        s = sorted(vals)
        n = len(s)
        m = s[n//2] if n % 2 else (s[n//2 - 1] + s[n//2]) / 2
        assert r.median() == m

def test_perf_100k():
    r = RollingMedian()
    random.seed(1)
    t0 = time.monotonic()
    for _ in range(100_000):
        r.add(random.random())
    assert r.count() == 100_000
    assert r.median() == pytest.approx(0.5, abs=0.01)
    assert time.monotonic() - t0 < 2.0

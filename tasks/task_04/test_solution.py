import pytest
from ratelimit import TokenBucket

class FakeClock:
    def __init__(self): self.t = 1000.0
    def __call__(self): return self.t
    def advance(self, s): self.t += s

def test_starts_full():
    b = TokenBucket(5, 1, clock=FakeClock())
    assert b.try_take(5) is True

def test_over_capacity_raises():
    b = TokenBucket(5, 1, clock=FakeClock())
    with pytest.raises(ValueError):
        b.try_take(6)

def test_no_refill_when_empty_and_rate0():
    c = FakeClock(); b = TokenBucket(1, 0, clock=c)
    assert b.try_take() is True
    c.advance(100)
    assert b.try_take() is False

def test_continuous_refill():
    c = FakeClock(); b = TokenBucket(2, 2, clock=c)
    assert b.try_take(2)
    c.advance(1.0)
    assert b.try_take(2)  # exactly refilled

def test_cap_at_capacity():
    c = FakeClock(); b = TokenBucket(2, 10, clock=c)
    c.advance(5)  # would refill 50, capped at 2
    assert b.try_take(2)
    assert not b.try_take()

def test_fractional():
    c = FakeClock(); b = TokenBucket(1, 1, clock=c)
    assert b.try_take(0.75)
    assert not b.try_take(0.5)
    c.advance(0.25)
    assert b.try_take(0.5)

def test_same_instant_no_double_refill():
    c = FakeClock(); b = TokenBucket(2, 1, clock=c)
    assert b.try_take(2)
    assert b.try_take() is False
    assert b.try_take() is False  # still empty, no phantom refill

def test_no_direct_time_calls():
    import time, ratelimit, inspect
    src = inspect.getsource(ratelimit)
    assert "time.monotonic()" not in src.split("clock=time.monotonic")[1].split("\n", 1)[1]

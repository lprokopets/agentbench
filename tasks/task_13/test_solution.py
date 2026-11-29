import pytest
from alloc import allocate


def test_thirds():
    assert allocate(100, [1, 1, 1]) == [34, 33, 33]


def test_exact():
    assert allocate(100, [50, 30, 20]) == [50, 30, 20]
    assert allocate(100, [1, 1, 1, 1]) == [25, 25, 25, 25]


def test_negative():
    assert allocate(-100, [1, 1, 1]) == [-34, -33, -33]
    assert sum(allocate(-101, [3, 2, 2])) == -101


def test_seven():
    assert allocate(7, [3, 2, 2]) == [3, 2, 2]


def test_six():
    assert allocate(6, [3, 2, 2]) == [2, 2, 2]


def test_zero_amount():
    assert allocate(0, [1, 2]) == [0, 0]
    assert allocate(0, [0, 0]) == [0, 0]


def test_empty():
    assert allocate(0, []) == []
    assert allocate(5, []) is None


def test_zero_weights():
    assert allocate(10, [0, 0]) is None


def test_bad_inputs():
    assert allocate(10, [1, -1]) is None
    assert allocate(10, [1, "x"]) is None
    assert allocate(10.0, [1]) is None
    assert allocate("10", [1]) is None


def test_n_override():
    assert allocate(100, [1, 1, 1], n=2) == [50, 50]
    assert allocate(100, [1, 1, 1], n=3) == [34, 33, 33]


def test_sum_invariant():
    for amt in [-97, -13, 1, 7, 99, 1000]:
        for w in [[3, 2, 2], [1, 1, 1], [7, 3], [1, 0, 4]]:
            r = allocate(amt, w)
            assert sum(r) == amt
            assert len(r) == len(w)


def test_decimal_weights():
    from decimal import Decimal
    assert allocate(10, [Decimal("1.5"), Decimal("1.5")]) == [5, 5]


def test_big():
    r = allocate(10**12, [1, 2, 3, 4])
    assert sum(r) == 10**12

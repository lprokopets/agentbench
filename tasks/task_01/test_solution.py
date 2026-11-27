import pytest
from ledger import split_bill


def test_exact_sum():
    assert sum(split_bill(1005, 4)) == 1005

def test_fairness_basic():
    assert split_bill(1005, 4) == [252, 251, 251, 251]

def test_zero_people():
    assert split_bill(100, 0) == []

def test_one_person():
    assert split_bill(999, 1) == [999]

def test_negative():
    assert split_bill(-7, 3) == [-2, -2, -3]

def test_exact_division():
    assert split_bill(96, 4) == [24, 24, 24, 24]

def test_large():
    r = split_bill(10**15 + 3, 7)
    assert sum(r) == 10**15 + 3
    assert max(r) - min(r) <= 1
    assert sorted(r, reverse=True) == r  # largest first

def test_huge_single():
    assert split_bill(10**18, 1) == [10**18]

def test_no_floats_in_source():
    import inspect, ledger
    src = inspect.getsource(ledger)
    assert "round(" not in src and "/ people" not in src.replace("// people", "")

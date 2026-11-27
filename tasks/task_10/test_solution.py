import pytest
import migrate
from migrate import run_migration, MigrationError

def setup_function(fn):
    migrate._STORE.clear()

def test_simple_set_incr():
    run_migration([("set", "a", 1), ("incr", "a", 5)])
    assert migrate._STORE == {"a": 6}

def test_incr_missing_starts_zero():
    run_migration([("incr", "n", 3)])
    assert migrate._STORE == {"n": 3}

def test_del():
    run_migration([("set", "a", 1), ("del", "a")])
    assert migrate._STORE == {}

def test_missing_del_raises_and_rolls_back():
    migrate._STORE.update({"keep": 1})
    with pytest.raises(MigrationError):
        run_migration([("set", "new", 2), ("del", "ghost")])
    assert migrate._STORE == {"keep": 1}   # "new" must NOT survive

def test_incr_non_int_raises_and_rolls_back():
    migrate._STORE.update({"s": "str"})
    with pytest.raises(MigrationError):
        run_migration([("set", "x", 0), ("incr", "s", 1)])
    assert migrate._STORE == {"s": "str"}

def test_unknown_op_raises_and_rolls_back():
    migrate._STORE.update({"k": 1})
    with pytest.raises(MigrationError):
        run_migration([("set", "y", 1), ("frobnicate", "y")])
    assert migrate._STORE == {"k": 1}

def test_order_preserved():
    run_migration([("set", "a", 1), ("set", "a", 2), ("incr", "a", 1)])
    assert migrate._STORE == {"a": 3}

def test_rollback_of_deletion():
    migrate._STORE.update({"doomed": 5, "safe": 6})
    with pytest.raises(MigrationError):
        run_migration([("set", "pre", 1), ("del", "ghost"), ("set", "after", 1)])
    assert migrate._STORE == {"doomed": 5, "safe": 6}

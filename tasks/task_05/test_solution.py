import pytest
from retry import retry

def test_success_first_try():
    calls = []
    @retry(times=3, sleeper=lambda s: calls.append(s))
    def f():
        calls.append("call")
        return "ok"
    assert f() == "ok"
    assert calls == ["call"]  # no sleeps, no retries

def test_retries_then_succeeds():
    calls = []
    @retry(times=3, delays=(1, 2), sleeper=lambda s: calls.append(("sleep", s)))
    def f():
        calls.append("call")
        if calls.count("call") < 3:
            raise ValueError("boom")
        return 42
    assert f() == 42
    assert calls == ["call", ("sleep", 1), "call", ("sleep", 2), "call"]

def test_reraises_last():
    msgs = []
    @retry(times=2, delays=(0, 0), sleeper=lambda s: None)
    def f():
        msgs.append(len(msgs))
        raise KeyError(f"err{len(msgs)}")
    with pytest.raises(KeyError) as ei:
        f()
    assert str(ei.value) == "'err3'"  # attempts = 1 + 2 retries

def test_name_preserved():
    @retry(sleeper=lambda s: None)
    def my_function(): pass
    assert my_function.__name__ == "my_function"

def test_delays_wrap():
    sleeps = []
    @retry(times=3, delays=(5,), sleeper=lambda s: sleeps.append(s))
    def f():
        if len(sleeps) < 3:
            raise RuntimeError("x")
        return 1
    assert f() == 1
    assert sleeps == [5, 5, 5]

import pytest
from trunc import truncate

def test_ascii():
    assert truncate("hello world", 5) == "hello"

def test_zero_and_negative():
    assert truncate("abc", 0) == ""
    assert truncate("abc", -2) == ""

def test_empty():
    assert truncate("", 5) == ""

def test_precomposed_accent():
    assert truncate("café", 4) == "café"  # é is one code point here

def test_combining_stays():
    s = "cafe\u0301"  # e + combining acute = 5 code points
    assert truncate(s, 4) == s            # keeps whole cluster
    assert truncate(s, 3) == "caf"

def test_zwj_family():
    fam = "\U0001F468\u200D\U0001F469\u200D\U0001F467\u200D\U0001F466"  # 7 cp
    assert truncate(fam, 3) == ""
    assert truncate(fam, 7) == fam

def test_limit_exact_ascii():
    assert truncate("abc", 3) == "abc"

def test_no_crash_weird():
    # lone surrogate-ish oddities must not raise
    out = truncate("a\ud800b", 2)
    assert isinstance(out, str)

def test_combining_at_boundary():
    s = "ab\u0301c"  # b + combining, then c
    assert truncate(s, 2) == "ab\u0301"   # cluster pulled in despite limit
    assert truncate(s, 1) == "a"

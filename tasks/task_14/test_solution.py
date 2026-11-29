import pytest
from gmatch import glob_match


def test_star_basic():
    assert glob_match("*.py", "a.py") is True
    assert glob_match("*.py", "src/a.py") is False
    assert glob_match("src/*.py", "src/a.py") is True
    assert glob_match("src/*.py", "src/sub/a.py") is False


def test_doublestar():
    assert glob_match("src/**", "src/x/y/z.py") is True
    assert glob_match("src/**", "src") is True
    assert glob_match("src/**", "other/x") is False
    assert glob_match("**/*.py", "a.py") is True
    assert glob_match("**/*.py", "x/y/a.py") is True
    assert glob_match("**/*.py", "a.txt") is False


def test_doublestar_empty_middle():
    assert glob_match("a/**/b", "a/b") is True
    assert glob_match("a/**/b", "a/x/y/b") is True
    assert glob_match("a/**/b", "a/x/y/c") is False


def test_invalid_patterns():
    assert glob_match("a**b", "a/b") is False
    assert glob_match("a**b", "ab") is False
    assert glob_match("a**b", "anything") is False


def test_question():
    assert glob_match("?", "a") is True
    assert glob_match("?", "/") is False
    assert glob_match("a?c", "abc") is True
    assert glob_match("a?c", "abbc") is False


def test_classes():
    assert glob_match("[abc].txt", "b.txt") is True
    assert glob_match("[abc].txt", "d.txt") is False
    assert glob_match("[!abc].txt", "d.txt") is True
    assert glob_match("[!abc].txt", "b.txt") is False
    assert glob_match("[^abc].txt", "d.txt") is True
    assert glob_match("[a-c]x", "bx") is True
    assert glob_match("[a-c]x", "dx") is False


def test_unclosed_class():
    assert glob_match("[", "x") is False
    assert glob_match("a[b", "ab") is False


def test_empty():
    assert glob_match("", "x") is False
    assert glob_match("x", "") is False


def test_slash_stripping():
    assert glob_match("/a/b", "a/b") is True
    assert glob_match("a/b", "/a/b") is True
    assert glob_match("a/b/", "a/b") is True
    assert glob_match("a/b", "a/b/") is True


def test_no_raise():
    assert glob_match(None, "x") is False
    assert glob_match("x", None) is False
    assert glob_match(5, 5) is False


def test_exact():
    assert glob_match("a/b/c.py", "a/b/c.py") is True
    assert glob_match("a/b/c.py", "a/b/d.py") is False


def test_star_empty():
    assert glob_match("a*b", "ab") is True
    assert glob_match("*.py", ".py") is True

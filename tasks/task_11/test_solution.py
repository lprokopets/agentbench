import pytest
from plog import parse_log

SPEC1 = "INFO|app,db|int word"
SPEC2 = "WARN|sys|quoted path"

def test_basic():
    r = parse_log("INFO app n=5 name=x", SPEC1)
    assert r == {"level": "INFO", "tag": "app", "fields": [("n", 5), ("name", "x")]}

def test_second_tag():
    r = parse_log("INFO db n=-3 name=y", SPEC1)
    assert r["tag"] == "db" and r["fields"] == [("n", -3), ("name", "y")]

def test_unknown_tag():
    assert parse_log("INFO web n=5", SPEC1) is None

def test_bad_int():
    assert parse_log("INFO app n=5x name=y", SPEC1) is None

def test_missing_field():
    assert parse_log("INFO app n=5", SPEC1) is None

def test_trailing():
    assert parse_log("INFO app n=5 name=x extra=1", SPEC1) is None

def test_wrong_order():
    assert parse_log("INFO app name=x n=5", SPEC1) is None

def test_wrong_level():
    assert parse_log("WARN app n=5 name=x", SPEC1) is None

def test_quoted_ok():
    r = parse_log('WARN sys msg="hello world" file=/var/log', SPEC2)
    assert r == {"level": "WARN", "tag": "sys",
                 "fields": [("msg", "hello world"), ("file", "/var/log")]}

def test_quoted_required():
    assert parse_log("WARN sys msg=nope file=/x", SPEC2) is None

def test_inner_quotes():
    assert parse_log('WARN sys msg="a"b" file=/x', SPEC2) is None

def test_path_bad():
    assert parse_log('WARN sys msg="x" file=var/log', SPEC2) is None

def test_no_raise():
    assert parse_log(None, SPEC1) is None
    assert parse_log("INFO app n=5 name=x", "") is None
    assert parse_log("", SPEC1) is None

import pytest
from csvparser import parse_csv


def test_basic():
    assert parse_csv('a,b,c') == [['a','b','c']]

def test_quoted_comma():
    assert parse_csv('x,"y,z"') == [['x','y,z']]

def test_escaped_quotes():
    assert parse_csv('"say ""hi""",2') == [['say "hi"','2']]

def test_empty_trailing():
    assert parse_csv('a,') == [['a','']]

def test_empty_text():
    assert parse_csv('') == []

def test_only_empty_quoted():
    assert parse_csv('""') == [['']]

def test_multiline_in_quotes():
    assert parse_csv('"multi\nline",b') == [['multi\nline','b']]

def test_quote_in_unquoted():
    assert parse_csv('it"s,b') == [['it"s','b']]

def test_trailing_newline():
    assert parse_csv('a,b\n') == [['a','b']]

def test_no_strip():
    assert parse_csv(' a , b ') == [[' a ',' b ']]

def test_ambiguous_concat():
    # quoted field directly followed by another quoted field after comma
    assert parse_csv('"a","b"') == [['a','b']]

def test_escaped_quote_alone():
    assert parse_csv('"""x"""') == [['"x"']]

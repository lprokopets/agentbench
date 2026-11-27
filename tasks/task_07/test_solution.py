from report import summarize

def test_basic_totals():
    ev = [{"user":"a","kind":"click","ms":120},
          {"user":"a","kind":"click","ms":100},
          {"user":"a","kind":"scroll","ms":40}]
    assert summarize(ev) == {"a": {"click": 220, "scroll": 40}}

def test_interleaved_users():
    ev = [{"user":"a","kind":"x","ms":1},
          {"user":"b","kind":"x","ms":2},
          {"user":"a","kind":"x","ms":3}]
    assert summarize(ev) == {"a": {"x": 4}, "b": {"x": 2}}

def test_order_first_appearance():
    ev = [{"user":"z","kind":"k2","ms":1},
          {"user":"a","kind":"k1","ms":2},
          {"user":"z","kind":"k1","ms":3}]
    out = summarize(ev)
    assert list(out.keys()) == ["z", "a"]
    assert list(out["z"].keys()) == ["k2", "k1"]

def test_empty():
    assert summarize([]) == {}

def test_negative_ms():
    ev = [{"user":"a","kind":"t","ms":-5},
          {"user":"a","kind":"t","ms":3}]
    assert summarize(ev) == {"a": {"t": -2}}

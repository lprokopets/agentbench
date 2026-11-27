import pytest
from scheduler import next_ping

NY = "America/New_York"
KOL = "Asia/Kolkata"

def test_summer_ny():
    assert next_ping(1783262400, NY) == "2026-07-05T10:40:00-04:00"

def test_winter_ny():
    assert next_ping(1798833600, NY) == "2027-01-01T15:00:00-05:00"

def test_half_hour_offset():
    assert next_ping(1783262400, KOL) == "2026-07-05T20:10:00+05:30"

def test_utc_zone():
    assert next_ping(1783262400, "UTC") == "2026-07-05T14:40:00+00:00"

def test_truncation():
    # fractional seconds must be dropped, not rounded
    assert next_ping(1783262400.75, NY) == "2026-07-05T10:40:00-04:00"

def test_dst_transition_hour():
    assert next_ping(1773011400, NY) == "2026-03-08T19:10:00-04:00"

def test_round_trip_against_zoneinfo():
    from datetime import datetime
    from zoneinfo import ZoneInfo
    for ts in (1700000000, 1750000000, 1790000000, 1773011400):
        expect = datetime.fromtimestamp(ts, tz=ZoneInfo("America/Chicago")).isoformat()
        assert next_ping(ts, "America/Chicago") == expect

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

def next_ping(ts, tz_name):
    dt = datetime.fromtimestamp(int(ts), tz=ZoneInfo(tz_name))
    return dt.isoformat()

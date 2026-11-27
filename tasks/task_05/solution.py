import time
from functools import wraps

def retry(times=3, delays=(1, 2, 4), sleeper=time.sleep):
    def deco(fn):
        @wraps(fn)
        def wrapper(*a, **k):
            try:
                return fn(*a, **k)
            except Exception:
                last = None
                for i in range(times):
                    if sleeper is not None:
                        sleeper(delays[i % len(delays)])
                    try:
                        return fn(*a, **k)
                    except Exception as e:
                        last = e
                raise last
        return wrapper
    return deco

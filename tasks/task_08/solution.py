import threading

class Keystore:
    def __init__(self):
        self._lock = threading.Lock()
        self._d = {}   # key -> (value, seq)
        self._seq = 0

    def put(self, key, value):
        with self._lock:
            self._seq += 1
            self._d[key] = (value, self._seq)
            return self._seq

    def put_if_absent(self, key, value):
        with self._lock:
            if key in self._d:
                return self._d[key][1]
            self._seq += 1
            self._d[key] = (value, self._seq)
            return self._seq

    def get(self, key):
        with self._lock:
            return self._d.get(key)

    def cas(self, key, value, expected_seq):
        with self._lock:
            cur = self._d.get(key)
            if cur is None or cur[1] != expected_seq:
                return False
            self._seq += 1
            self._d[key] = (value, self._seq)
            return True

    def snapshot(self):
        with self._lock:
            return dict(self._d)

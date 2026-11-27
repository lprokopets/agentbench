import time

class TokenBucket:
    def __init__(self, capacity, refill_rate, clock=time.monotonic):
        self.capacity = capacity
        self.rate = refill_rate
        self.clock = clock
        self.tokens = capacity
        self.last = clock()

    def _refill(self):
        now = self.clock()
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
        self.last = now

    def try_take(self, tokens=1):
        if tokens > self.capacity:
            raise ValueError("more than capacity")
        self._refill()
        if self.tokens >= tokens:
            self.tokens -= tokens
            return True
        return False

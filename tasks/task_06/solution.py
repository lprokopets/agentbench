import heapq

class RollingMedian:
    def __init__(self):
        self.lo = []  # max-heap (negated)
        self.hi = []  # min-heap
        self.n = 0

    def add(self, value):
        if not self.lo or value <= -self.lo[0]:
            heapq.heappush(self.lo, -value)
        else:
            heapq.heappush(self.hi, value)
        if len(self.lo) > len(self.hi) + 1:
            heapq.heappush(self.hi, -heapq.heappop(self.lo))
        elif len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))
        self.n += 1

    def median(self):
        if self.n == 0:
            raise IndexError("empty")
        if self.n % 2:
            return float(-self.lo[0])
        return (-self.lo[0] + self.hi[0]) / 2

    def count(self):
        return self.n

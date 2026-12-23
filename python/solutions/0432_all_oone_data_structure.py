"""
A key counter supporting increment, decrement, and fetching a key with the
largest or smallest count.
Approach: a count dict plus two lazy heaps (max and min); every update pushes
a fresh entry and stale entries are discarded when read.
Time: O(log n) amortised per operation. Space: O(operations).
"""
import heapq
from collections import defaultdict


class AllOne:
    def __init__(self):
        self.counts = defaultdict(int)
        self.max_heap = []  # (-count, key)
        self.min_heap = []  # (count, key)

    def _push(self, key):
        c = self.counts[key]
        if c > 0:
            heapq.heappush(self.max_heap, (-c, key))
            heapq.heappush(self.min_heap, (c, key))

    def inc(self, key: str) -> None:
        self.counts[key] += 1
        self._push(key)

    def dec(self, key: str) -> None:
        self.counts[key] -= 1
        if self.counts[key] == 0:
            del self.counts[key]
        else:
            self._push(key)

    def getMaxKey(self) -> str:
        while self.max_heap:
            neg_c, key = self.max_heap[0]
            if self.counts.get(key, 0) == -neg_c:
                return key
            heapq.heappop(self.max_heap)
        return ""

    def getMinKey(self) -> str:
        while self.min_heap:
            c, key = self.min_heap[0]
            if self.counts.get(key, 0) == c:
                return key
            heapq.heappop(self.min_heap)
        return ""


if __name__ == "__main__":
    ao = AllOne()
    ao.inc("hello")
    ao.inc("hello")
    assert ao.getMaxKey() == "hello"
    assert ao.getMinKey() == "hello"
    ao.inc("leet")
    assert ao.getMaxKey() == "hello"
    assert ao.getMinKey() == "leet"
    ao.dec("hello")
    ao.dec("hello")
    assert ao.getMaxKey() == "leet"
    print("OK")

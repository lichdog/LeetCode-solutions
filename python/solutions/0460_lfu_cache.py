"""
Least-frequently-used cache with least-recently-used tie-breaking.
Approach: group keys by use count in ordered dicts; track the minimum count
so eviction removes its oldest key.
Time: O(1) per operation. Space: O(capacity).
"""
from collections import OrderedDict, defaultdict


class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.values = {}
        self.counts = {}
        self.by_count = defaultdict(OrderedDict)  # count -> keys, LRU first
        self.min_count = 0

    def _touch(self, key):
        count = self.counts[key]
        del self.by_count[count][key]
        if count == self.min_count and not self.by_count[count]:
            self.min_count += 1
        self.counts[key] = count + 1
        self.by_count[count + 1][key] = None

    def get(self, key: int) -> int:
        if key not in self.values:
            return -1
        self._touch(key)
        return self.values[key]

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return
        if key in self.values:
            self.values[key] = value
            self._touch(key)
            return
        if len(self.values) == self.capacity:
            evicted, _ = self.by_count[self.min_count].popitem(last=False)
            del self.values[evicted]
            del self.counts[evicted]
        self.values[key] = value
        self.counts[key] = 1
        self.by_count[1][key] = None
        self.min_count = 1


if __name__ == "__main__":
    cache = LFUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)
    assert cache.get(2) == -1
    assert cache.get(3) == 3
    cache.put(4, 4)
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4
    print("OK")

"""
Key-value store where get returns the value set at the largest timestamp not exceeding the query.
Approach: per-key append-only lists of (timestamp, value); binary search on get. Timestamps increase per key.
Time: O(log n) get, O(1) set. Space: O(n).
"""
from bisect import bisect_right
from collections import defaultdict


class TimeMap:
    def __init__(self):
        self.data = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.data[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        entries = self.data.get(key, [])
        i = bisect_right(entries, (timestamp, chr(0x10FFFF))) - 1
        return entries[i][1] if i >= 0 else ""


if __name__ == "__main__":
    tm = TimeMap()
    tm.set("foo", "bar", 1)
    assert tm.get("foo", 1) == "bar"
    assert tm.get("foo", 3) == "bar"
    tm.set("foo", "bar2", 4)
    assert tm.get("foo", 4) == "bar2"
    assert tm.get("foo", 5) == "bar2"
    print("OK")

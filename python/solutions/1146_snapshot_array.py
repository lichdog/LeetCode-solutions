"""
Array supporting set(index, val), snap() which records the current state
and returns an increasing snap id, and get(index, snap_id) returning the
value at that snapshot.
Approach: per index keep a history list of (snap id, value) pairs,
appending only on change of snap era; get binary-searches the history.
Time: O(log snaps) for get, O(1) amortised otherwise. Space: O(sets).
"""
from bisect import bisect_right


class SnapshotArray:
    def __init__(self, length: int):
        self.history = [[(-1, 0)] for _ in range(length)]
        self.snap_id = 0

    def set(self, index: int, val: int) -> None:
        hist = self.history[index]
        if hist[-1][0] == self.snap_id:
            hist[-1] = (self.snap_id, val)
        else:
            hist.append((self.snap_id, val))

    def snap(self) -> int:
        self.snap_id += 1
        return self.snap_id - 1

    def get(self, index: int, snap_id: int) -> int:
        hist = self.history[index]
        pos = bisect_right(hist, (snap_id, 10 ** 18)) - 1
        return hist[pos][1]


if __name__ == "__main__":
    arr = SnapshotArray(3)
    arr.set(0, 5)
    assert arr.snap() == 0
    arr.set(0, 6)
    assert arr.get(0, 0) == 5
    assert arr.snap() == 1
    assert arr.get(0, 1) == 6
    assert arr.get(2, 0) == 0
    print("OK")

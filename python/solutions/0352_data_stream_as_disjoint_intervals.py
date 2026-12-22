"""
Maintain a stream of integers as a list of disjoint sorted intervals.
Approach: keep intervals sorted by start; binary-search the insertion point, then merge with the neighbours the new value touches.
Time: O(n) per addNum, O(n) per getIntervals. Space: O(n).
"""
import bisect
from typing import List


class SummaryRanges:
    def __init__(self):
        self.starts = []
        self.intervals = []

    def addNum(self, value: int) -> None:
        i = bisect.bisect_right(self.starts, value)
        # Already covered by the previous interval.
        if i > 0 and self.intervals[i - 1][1] >= value:
            return
        merge_left = i > 0 and self.intervals[i - 1][1] == value - 1
        merge_right = i < len(self.intervals) \
            and self.intervals[i][0] == value + 1
        if merge_left and merge_right:
            self.intervals[i - 1][1] = self.intervals[i][1]
            del self.starts[i], self.intervals[i]
        elif merge_left:
            self.intervals[i - 1][1] = value
        elif merge_right:
            self.intervals[i][0] = value
            self.starts[i] = value
        else:
            self.starts.insert(i, value)
            self.intervals.insert(i, [value, value])

    def getIntervals(self) -> List[List[int]]:
        return [list(iv) for iv in self.intervals]


if __name__ == "__main__":
    ranges = SummaryRanges()
    ranges.addNum(1)
    assert ranges.getIntervals() == [[1, 1]]
    ranges.addNum(3)
    assert ranges.getIntervals() == [[1, 1], [3, 3]]
    ranges.addNum(7)
    assert ranges.getIntervals() == [[1, 1], [3, 3], [7, 7]]
    ranges.addNum(2)
    assert ranges.getIntervals() == [[1, 3], [7, 7]]
    ranges.addNum(6)
    assert ranges.getIntervals() == [[1, 3], [6, 7]]
    print("OK")

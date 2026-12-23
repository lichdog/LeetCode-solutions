"""
Count intervals that are not covered by any other interval, where
[a, b) covers [c, d) when a <= c and d <= b.
Approach: sort by start ascending and end descending; an interval is
covered exactly when some earlier interval already reaches at least its
end, tracked as a running maximum.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda iv: (iv[0], -iv[1]))
        kept = 0
        max_end = -1
        for _, end in intervals:
            if end > max_end:
                kept += 1
                max_end = end
        return kept


if __name__ == "__main__":
    sol = Solution()
    assert sol.removeCoveredIntervals([[1, 4], [3, 6], [2, 8]]) == 2
    assert sol.removeCoveredIntervals([[1, 4], [2, 3]]) == 1
    print("OK")

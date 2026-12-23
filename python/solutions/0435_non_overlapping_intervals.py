"""
Fewest intervals to remove so the rest do not overlap (touching is allowed).
Approach: greedy by earliest finishing time, keeping an interval whenever it
starts at or after the last kept end.
Time: O(n log n). Space: O(1).
"""
from typing import List


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda iv: iv[1])
        removed = 0
        last_end = float("-inf")
        for start, end in intervals:
            if start >= last_end:
                last_end = end
            else:
                removed += 1
        return removed


if __name__ == "__main__":
    sol = Solution()
    assert sol.eraseOverlapIntervals(
        [[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    assert sol.eraseOverlapIntervals([[1, 2], [1, 2], [1, 2]]) == 2
    assert sol.eraseOverlapIntervals([[1, 2], [2, 3]]) == 0
    print("OK")

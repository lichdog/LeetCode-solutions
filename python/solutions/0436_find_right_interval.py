"""
For each interval, the interval with the smallest start that is at least its
end, or -1.
Approach: sort starts with their original indices and binary search each end.
Time: O(n log n). Space: O(n).
"""
from bisect import bisect_left
from typing import List


class Solution:
    def findRightInterval(self, intervals: List[List[int]]) -> List[int]:
        starts = sorted((iv[0], i) for i, iv in enumerate(intervals))
        start_values = [s for s, _ in starts]
        out = []
        for _, end in intervals:
            pos = bisect_left(start_values, end)
            out.append(starts[pos][1] if pos < len(starts) else -1)
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sol.findRightInterval([[1, 2]]) == [-1]
    assert sol.findRightInterval([[3, 4], [2, 3], [1, 2]]) == [-1, 0, 1]
    assert sol.findRightInterval([[1, 4], [2, 3], [3, 4]]) == [-1, 2, -1]
    print("OK")

"""
Visit points in order, moving each second one step in any of the eight
directions (including diagonals); return the minimum total time.
Approach: between consecutive points the Chebyshev distance
max(|dx|, |dy|) is optimal; sum it over segments.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def minTimeToVisitAllPoints(self, points: List[List[int]]) -> int:
        return sum(max(abs(x2 - x1), abs(y2 - y1))
                   for (x1, y1), (x2, y2) in zip(points, points[1:]))


if __name__ == "__main__":
    sol = Solution()
    assert sol.minTimeToVisitAllPoints([[1, 1], [3, 4], [-1, 0]]) == 7
    assert sol.minTimeToVisitAllPoints([[3, 2], [-2, 2]]) == 5
    print("OK")

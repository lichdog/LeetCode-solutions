"""
Largest area of any triangle formed by three of the points.
Approach: try every triple; area is half the cross-product magnitude.
Time: O(n^3). Space: O(1).
"""
from typing import List
from itertools import combinations


class Solution:
    def largestTriangleArea(self, points: List[List[int]]) -> float:
        return max(abs((x2-x1)*(y3-y1) - (x3-x1)*(y2-y1)) / 2
                   for (x1,y1),(x2,y2),(x3,y3) in combinations(points, 3))


if __name__ == "__main__":
    s = Solution()
    assert s.largestTriangleArea([[0,0],[0,1],[1,0],[0,2],[2,0]]) == 2.0
    assert s.largestTriangleArea([[1,0],[0,0],[0,1]]) == 0.5
    print("OK")

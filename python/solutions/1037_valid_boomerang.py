"""
Whether three points form a boomerang: distinct and not collinear.
Approach: cross product of the two edge vectors is non-zero.
Time: O(1). Space: O(1).
"""
from typing import List


class Solution:
    def isBoomerang(self, points: List[List[int]]) -> bool:
        (x1, y1), (x2, y2), (x3, y3) = points
        return (x2 - x1) * (y3 - y1) != (x3 - x1) * (y2 - y1)


if __name__ == "__main__":
    sol = Solution()
    assert sol.isBoomerang([[1, 1], [2, 3], [3, 2]]) is True
    assert sol.isBoomerang([[1, 1], [2, 2], [3, 3]]) is False
    print("OK")

"""
Return whether all the points lie on a single straight line.
Approach: the direction from the first point to the second must be
parallel to the direction to every other point (cross product zero).
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def checkStraightLine(self, coordinates: List[List[int]]) -> bool:
        x0, y0 = coordinates[0]
        dx = coordinates[1][0] - x0
        dy = coordinates[1][1] - y0
        return all(dx * (y - y0) == dy * (x - x0)
                   for x, y in coordinates[2:])


if __name__ == "__main__":
    sol = Solution()
    assert sol.checkStraightLine(
        [[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7]]) is True
    assert sol.checkStraightLine(
        [[1, 1], [2, 2], [3, 4], [4, 5], [5, 6], [7, 7]]) is False
    print("OK")

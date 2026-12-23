"""
Total projection area of stacked cubes from top, front, and side.
Approach: top counts nonzero cells; front/side sum row/column maxima.
Time: O(r*c). Space: O(1).
"""
from typing import List


class Solution:
    def projectionArea(self, grid: List[List[int]]) -> int:
        top = sum(1 for row in grid for v in row if v)
        front = sum(max(row) for row in grid)
        side = sum(max(col) for col in zip(*grid))
        return top + front + side


if __name__ == "__main__":
    s = Solution()
    assert s.projectionArea([[1,2],[3,4]]) == 17
    assert s.projectionArea([[2]]) == 5
    assert s.projectionArea([[1,0],[0,2]]) == 8
    print("OK")

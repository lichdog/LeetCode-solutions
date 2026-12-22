"""
Minimum total Manhattan distance for everyone to meet at one cell.
Approach: rows and columns separate; the median of the home rows (and of the home columns) minimises each 1D sum.
Time: O(rows * cols). Space: O(number of homes).
"""
from typing import List


class Solution:
    def minTotalDistance(self, grid: List[List[int]]) -> int:
        rows = [r for r, row in enumerate(grid) for v in row if v == 1]
        cols = sorted(c for row in grid for c, v in enumerate(row) if v == 1)

        def cost(coords):
            median = coords[len(coords) // 2]
            return sum(abs(x - median) for x in coords)

        return cost(rows) + cost(cols)


if __name__ == "__main__":
    sol = Solution()
    assert sol.minTotalDistance([[1, 0, 0, 0, 1],
                                 [0, 0, 0, 0, 0],
                                 [0, 0, 1, 0, 0]]) == 6
    assert sol.minTotalDistance([[1, 1]]) == 1
    print("OK")

"""
Perimeter of the single island in a grid of land (1) and water (0).
Approach: each land cell adds four sides, minus one for each land neighbour
above or to the left (counted twice otherwise).
Time: O(mn). Space: O(1).
"""
from typing import List


class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        perimeter = 0
        for r, row in enumerate(grid):
            for c, cell in enumerate(row):
                if cell:
                    perimeter += 4
                    if r and grid[r - 1][c]:
                        perimeter -= 2
                    if c and row[c - 1]:
                        perimeter -= 2
        return perimeter


if __name__ == "__main__":
    sol = Solution()
    assert sol.islandPerimeter(
        [[0, 1, 0, 0], [1, 1, 1, 0], [0, 1, 0, 0], [1, 1, 0, 0]]) == 16
    assert sol.islandPerimeter([[1]]) == 4
    assert sol.islandPerimeter([[1, 0]]) == 4
    print("OK")

"""
Surface area of stacked cubes on a grid.
Approach: each stack contributes 4*height+2, minus twice the shared
faces with right and down neighbours.
Time: O(r*c). Space: O(1).
"""
from typing import List


class Solution:
    def surfaceArea(self, grid: List[List[int]]) -> int:
        ans = 0
        for i, row in enumerate(grid):
            for j, v in enumerate(row):
                if v:
                    ans += 4*v + 2
                if i:
                    ans -= 2*min(v, grid[i-1][j])
                if j:
                    ans -= 2*min(v, grid[i][j-1])
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.surfaceArea([[1,2],[3,4]]) == 34
    assert s.surfaceArea([[1,1,1],[1,0,1],[1,1,1]]) == 32
    assert s.surfaceArea([[1]]) == 6
    print("OK")

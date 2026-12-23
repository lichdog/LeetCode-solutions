"""
Raise building heights as much as possible without changing the skyline
from any side; return the total increase.
Approach: each cell may rise to min(row max, column max).
Time: O(r*c). Space: O(r + c).
"""
from typing import List


class Solution:
    def maxIncreaseKeepingSkyline(self, grid: List[List[int]]) -> int:
        rows = [max(r) for r in grid]
        cols = [max(c) for c in zip(*grid)]
        return sum(min(rows[i], cols[j]) - grid[i][j]
                   for i in range(len(grid)) for j in range(len(grid[0])))


if __name__ == "__main__":
    s = Solution()
    assert s.maxIncreaseKeepingSkyline(
        [[3,0,8,4],[2,4,5,7],[9,2,6,3],[0,3,1,0]]) == 35
    assert s.maxIncreaseKeepingSkyline([[1,2],[3,4]]) == 1
    print("OK")

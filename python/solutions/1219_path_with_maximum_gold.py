"""
Starting on any cell with gold, move 4-directionally collecting gold,
never revisiting a cell or entering a zero cell; maximise the total.
Approach: depth-first backtracking from every gold cell, temporarily
zeroing visited cells and restoring them on the way out.
Time: O(m*n*3^(m*n)) worst case. Space: O(m*n).
"""
from typing import List


class Solution:
    def getMaximumGold(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def dfs(i, j):
            gold = grid[i][j]
            grid[i][j] = 0
            best = 0
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n and grid[ni][nj]:
                    best = max(best, dfs(ni, nj))
            grid[i][j] = gold
            return gold + best

        return max((dfs(i, j) for i in range(m) for j in range(n)
                    if grid[i][j]), default=0)


if __name__ == "__main__":
    sol = Solution()
    assert sol.getMaximumGold([[0, 6, 0], [5, 8, 7], [0, 9, 0]]) == 24
    assert sol.getMaximumGold(
        [[1, 0, 7], [2, 0, 6], [3, 4, 5], [0, 3, 0], [9, 0, 20]]) == 28
    print("OK")

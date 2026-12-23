"""
Paths from start to target visiting every non-obstacle cell exactly once.
Approach: backtracking DFS counting remaining cells to visit.
Time: O(3^(cells)). Space: O(cells).
"""
from typing import List


class Solution:
    def uniquePathsIII(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        start = target = None
        empty = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    start = (r, c)
                elif grid[r][c] == 2:
                    target = (r, c)
                elif grid[r][c] == 0:
                    empty += 1
        self.count = 0

        def dfs(r, c, left):
            if (r, c) == target:
                if left == 0:
                    self.count += 1
                return
            grid[r][c] = -1
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] in (0, 2):
                    dfs(nr, nc, left - 1)
            grid[r][c] = 0

        dfs(start[0], start[1], empty + 1)
        return self.count


if __name__ == "__main__":
    sol = Solution()
    assert sol.uniquePathsIII([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, -1]]) == 2
    assert sol.uniquePathsIII([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 2]]) == 4
    assert sol.uniquePathsIII([[0, 1], [2, 0]]) == 0
    print("OK")

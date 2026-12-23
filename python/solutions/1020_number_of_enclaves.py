"""
Land cells that cannot reach the border moving through land.
Approach: flood fill from every border land cell, then count unreached land.
Time: O(rows * cols). Space: O(rows * cols).
"""
from collections import deque
from typing import List


class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        for r in range(rows):
            for c in (0, cols - 1):
                if grid[r][c] == 1:
                    queue.append((r, c))
        for c in range(cols):
            for r in (0, rows - 1):
                if grid[r][c] == 1:
                    queue.append((r, c))
        while queue:
            r, c = queue.popleft()
            if grid[r][c] != 1:
                continue
            grid[r][c] = 0
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    queue.append((nr, nc))
        return sum(sum(row) for row in grid)


if __name__ == "__main__":
    sol = Solution()
    assert sol.numEnclaves([[0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]) == 3
    assert sol.numEnclaves([[0, 1, 1, 0], [0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 0, 0]]) == 0
    print("OK")

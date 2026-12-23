"""
Count islands of 0s (4-directionally connected) that are completely
surrounded by 1s, i.e. not touching the grid border.
Approach: flood-fill from every border 0 to mark open water, then count
the remaining 0-components.
Time: O(m*n). Space: O(m*n).
"""
from collections import deque
from typing import List


class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        seen = [[False] * n for _ in range(m)]

        def flood(i, j):
            q = deque([(i, j)])
            seen[i][j] = True
            while q:
                x, y = q.popleft()
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if (0 <= nx < m and 0 <= ny < n
                            and not seen[nx][ny] and grid[nx][ny] == 0):
                        seen[nx][ny] = True
                        q.append((nx, ny))

        for i in range(m):
            for j in (0, n - 1):
                if grid[i][j] == 0 and not seen[i][j]:
                    flood(i, j)
        for j in range(n):
            for i in (0, m - 1):
                if grid[i][j] == 0 and not seen[i][j]:
                    flood(i, j)
        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0 and not seen[i][j]:
                    ans += 1
                    flood(i, j)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.closedIsland(
        [[1, 1, 1, 1, 1, 1, 1, 0],
         [1, 0, 0, 0, 0, 1, 1, 0],
         [1, 0, 1, 0, 1, 1, 1, 0],
         [1, 0, 0, 0, 0, 1, 0, 1],
         [1, 1, 1, 1, 1, 1, 1, 0]]) == 2
    assert sol.closedIsland([
        [1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 0, 1],
        [1, 0, 1, 0, 1, 0, 1],
        [1, 0, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1]]) == 2
    print("OK")

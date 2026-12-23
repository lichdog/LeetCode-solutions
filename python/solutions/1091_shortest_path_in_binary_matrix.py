"""
Shortest clear path (8-directional, through zeros) from top-left to bottom-right, counting cells, or -1.
Approach: breadth-first search.
Time: O(n^2). Space: O(n^2).
"""
from collections import deque
from typing import List


class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if grid[0][0] or grid[-1][-1]:
            return -1
        queue = deque([(0, 0, 1)])
        grid[0][0] = 1
        while queue:
            r, c, dist = queue.popleft()
            if (r, c) == (n - 1, n - 1):
                return dist
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                        grid[nr][nc] = 1
                        queue.append((nr, nc, dist + 1))
        return -1


if __name__ == "__main__":
    sol = Solution()
    assert sol.shortestPathBinaryMatrix([[0, 1], [1, 0]]) == 2
    assert sol.shortestPathBinaryMatrix([[0, 0, 0], [1, 1, 0], [1, 1, 0]]) == 4
    assert sol.shortestPathBinaryMatrix([[1, 0, 0], [1, 1, 0], [1, 1, 0]]) == -1
    print("OK")

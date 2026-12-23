"""
In a grid of land (1) and water (0), find the water cell farthest (by
Manhattan distance) from any land cell and return that distance, or -1
if there is no land or no water.
Approach: multi-source BFS seeded with all land cells; the last distance
reached is the answer.
Time: O(m*n). Space: O(m*n).
"""
from collections import deque
from typing import List


class Solution:
    def maxDistance(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        q = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    q.append((i, j))
        if not q or len(q) == m * n:
            return -1
        dist = [[-1] * n for _ in range(m)]
        for i, j in q:
            dist[i][j] = 0
        best = 0
        while q:
            i, j = q.popleft()
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n and dist[ni][nj] == -1:
                    dist[ni][nj] = dist[i][j] + 1
                    best = dist[ni][nj]
                    q.append((ni, nj))
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxDistance([[1, 0, 1], [0, 0, 0], [1, 0, 1]]) == 2
    assert sol.maxDistance([[1, 0, 0], [0, 0, 0], [0, 0, 0]]) == 4
    print("OK")

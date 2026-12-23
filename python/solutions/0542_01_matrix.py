"""
Summary: For each cell of a binary matrix, distance to the nearest 0.
Approach: Multi-source BFS seeded with all zero cells, expanding level by
level into unvisited neighbours.
Time: O(m*n). Space: O(m*n).
"""
from collections import deque
from typing import List


class Solution:
    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
        m, n = len(mat), len(mat[0])
        dist = [[-1] * n for _ in range(m)]
        queue = deque()
        for i in range(m):
            for j in range(n):
                if mat[i][j] == 0:
                    dist[i][j] = 0
                    queue.append((i, j))
        while queue:
            i, j = queue.popleft()
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n and dist[ni][nj] < 0:
                    dist[ni][nj] = dist[i][j] + 1
                    queue.append((ni, nj))
        return dist


if __name__ == "__main__":
    s = Solution()
    assert s.updateMatrix([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == [
        [0, 0, 0], [0, 1, 0], [0, 0, 0]]
    assert s.updateMatrix([[0, 0, 0], [0, 1, 0], [1, 1, 1]]) == [
        [0, 0, 0], [0, 1, 0], [1, 2, 1]]
    print("OK")

"""
Empty cell minimising total distance to all buildings, or -1 if none reaches every building.
Approach: BFS from each building, accumulating distances and reach counts on empty cells; answer is the min total among cells reached by all.
Time: O(buildings * rows * cols). Space: O(rows * cols).
"""
from collections import deque
from typing import List


class Solution:
    def shortestDistance(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        total = [[0] * cols for _ in range(rows)]
        reached = [[0] * cols for _ in range(rows)]
        buildings = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != 1:
                    continue
                buildings += 1
                dist = [[-1] * cols for _ in range(rows)]
                dist[r][c] = 0
                queue = deque([(r, c)])
                while queue:
                    cr, cc = queue.popleft()
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = cr + dr, cc + dc
                        if (0 <= nr < rows and 0 <= nc < cols
                                and grid[nr][nc] == 0 and dist[nr][nc] == -1):
                            dist[nr][nc] = dist[cr][cc] + 1
                            total[nr][nc] += dist[nr][nc]
                            reached[nr][nc] += 1
                            queue.append((nr, nc))
        best = min((total[r][c] for r in range(rows) for c in range(cols)
                    if grid[r][c] == 0 and reached[r][c] == buildings),
                   default=-1)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.shortestDistance([[1, 0, 2, 0, 1],
                                 [0, 0, 0, 0, 0],
                                 [0, 0, 1, 0, 0]]) == 7
    assert sol.shortestDistance([[1, 0]]) == 1
    assert sol.shortestDistance([[1]]) == -1
    print("OK")

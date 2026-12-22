"""
Fill each empty room with its distance to the nearest gate, in place.
Approach: multi-source BFS starting from every gate at once; the first visit to a room is its shortest distance.
Time: O(rows * cols). Space: O(rows * cols).
"""
from collections import deque
from typing import List

INF = 2147483647


class Solution:
    def wallsAndGates(self, rooms: List[List[int]]) -> None:
        if not rooms:
            return
        rows, cols = len(rooms), len(rooms[0])
        queue = deque((r, c) for r in range(rows) for c in range(cols)
                      if rooms[r][c] == 0)
        while queue:
            r, c = queue.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and rooms[nr][nc] == INF:
                    rooms[nr][nc] = rooms[r][c] + 1
                    queue.append((nr, nc))


if __name__ == "__main__":
    sol = Solution()
    rooms = [[INF, -1, 0, INF],
             [INF, INF, INF, -1],
             [INF, -1, INF, -1],
             [0, -1, INF, INF]]
    sol.wallsAndGates(rooms)
    assert rooms == [[3, -1, 0, 1],
                     [2, 2, 1, -1],
                     [1, -1, 2, -1],
                     [0, -1, 3, 4]]
    print("OK")

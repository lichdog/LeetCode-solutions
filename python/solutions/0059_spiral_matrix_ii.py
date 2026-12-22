"""
Fill an n x n matrix with 1..n^2 in clockwise spiral order.
Approach: walk with a direction vector, turning right whenever the next cell is blocked.
Time: O(n^2). Space: O(1) besides output.
"""
from typing import List


class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        grid = [[0] * n for _ in range(n)]
        r = c = 0
        dr, dc = 0, 1
        for val in range(1, n * n + 1):
            grid[r][c] = val
            nr, nc = r + dr, c + dc
            if not (0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0):
                dr, dc = dc, -dr
                nr, nc = r + dr, c + dc
            r, c = nr, nc
        return grid


if __name__ == "__main__":
    sol = Solution()
    assert sol.generateMatrix(3) == [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
    assert sol.generateMatrix(1) == [[1]]
    print("OK")

"""
Servers (1s) communicate if they share a row or column with another
server; count servers that communicate with at least one other.
Approach: count servers per row and per column; a server communicates
iff its row count or column count exceeds one.
Time: O(m*n). Space: O(m + n).
"""
from typing import List


class Solution:
    def countServers(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        rows = [sum(row) for row in grid]
        cols = [sum(grid[i][j] for i in range(m)) for j in range(n)]
        return sum(1 for i in range(m) for j in range(n)
                   if grid[i][j] and (rows[i] > 1 or cols[j] > 1))


if __name__ == "__main__":
    sol = Solution()
    assert sol.countServers([[1, 0], [0, 1]]) == 0
    assert sol.countServers([[1, 0], [1, 1]]) == 3
    assert sol.countServers(
        [[1, 1, 0, 0], [0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 0, 1]]) == 4
    print("OK")

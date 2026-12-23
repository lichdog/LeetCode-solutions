"""
In a binary grid, find the largest square subgrid whose border cells are
all 1, and return its area (0 if there is no 1).
Approach: runs of consecutive ones to the left and above each cell; for
each cell as bottom-right corner try sizes from large to small and check
the four borders in O(1).
Time: O(m*n*min(m,n)). Space: O(m*n).
"""
from typing import List


class Solution:
    def largest1BorderedSquare(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        left = [[0] * n for _ in range(m)]
        up = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    left[i][j] = (left[i][j - 1] if j else 0) + 1
                    up[i][j] = (up[i - 1][j] if i else 0) + 1
        best = 0
        for i in range(m):
            for j in range(n):
                size = min(left[i][j], up[i][j])
                while size > best:
                    top, left_col = i - size + 1, j - size + 1
                    if left[top][j] >= size and up[i][left_col] >= size:
                        best = size
                        break
                    size -= 1
        return best * best


if __name__ == "__main__":
    sol = Solution()
    assert sol.largest1BorderedSquare(
        [[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == 9
    assert sol.largest1BorderedSquare([[1, 1, 0, 0]]) == 1
    print("OK")

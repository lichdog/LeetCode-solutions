"""
Count square submatrices consisting entirely of ones.
Approach: DP where dp[i][j] is the side of the largest all-ones square
ending at (i, j): one plus the minimum of the top, left and diagonal
values when the cell is 1. Sum all dp values.
Time: O(m*n). Space: O(n).
"""
from typing import List


class Solution:
    def countSquares(self, matrix: List[List[int]]) -> int:
        prev = [0] * len(matrix[0])
        total = 0
        for row in matrix:
            cur = [0] * len(row)
            for j, cell in enumerate(row):
                if cell:
                    cur[j] = 1 + min(prev[j],
                                     cur[j - 1] if j else 0,
                                     prev[j - 1] if j else 0)
                    total += cur[j]
            prev = cur
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.countSquares(
        [[0, 1, 1, 1], [1, 1, 1, 1], [0, 1, 1, 1]]) == 15
    assert sol.countSquares([[1, 0, 1], [1, 1, 0], [1, 1, 0]]) == 7
    print("OK")

"""
Start with an m x n zero matrix; each index [r, c] increments row r and
column c by one. Count cells with odd values.
Approach: a cell is odd exactly when its row and column toggle parities
differ; count odd rows and odd columns and combine.
Time: O(m + n + indices). Space: O(m + n).
"""
from typing import List


class Solution:
    def oddCells(self, m: int, n: int, indices: List[List[int]]) -> int:
        rows = [0] * m
        cols = [0] * n
        for r, c in indices:
            rows[r] ^= 1
            cols[c] ^= 1
        odd_rows = sum(rows)
        odd_cols = sum(cols)
        return odd_rows * (n - odd_cols) + (m - odd_rows) * odd_cols


if __name__ == "__main__":
    sol = Solution()
    assert sol.oddCells(2, 3, [[0, 1], [1, 1]]) == 6
    assert sol.oddCells(2, 2, [[1, 1], [0, 0]]) == 0
    print("OK")

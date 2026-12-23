"""
For each cell, sum the submatrix within distance k in both directions.
Approach: 2D prefix sums, then clamp each block to the matrix bounds.
Time: O(mn). Space: O(mn).
"""
from typing import List


class Solution:
    def matrixBlockSum(self, mat: List[List[int]], k: int) -> List[List[int]]:
        m, n = len(mat), len(mat[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            row = 0
            for j in range(n):
                row += mat[i][j]
                pref[i + 1][j + 1] = pref[i][j + 1] + row
        out = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                r1, r2 = max(0, i - k), min(m, i + k + 1)
                c1, c2 = max(0, j - k), min(n, j + k + 1)
                out[i][j] = pref[r2][c2] - pref[r1][c2] - pref[r2][c1] + pref[r1][c1]
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.matrixBlockSum([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1) == [[12, 21, 16], [27, 45, 33], [24, 39, 28]]
    assert s.matrixBlockSum([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2) == [[45] * 3] * 3
    print("OK")

"""
In a non-negative matrix, find the largest side length of a square
submatrix whose sum is at most the threshold.
Approach: 2D prefix sums answer any square sum in O(1); feasibility of
a side length is monotone, so binary-search the largest feasible side.
Time: O(m*n*log(min(m,n))). Space: O(m*n).
"""
from typing import List


class Solution:
    def maxSideLength(self, mat: List[List[int]], threshold: int) -> int:
        m, n = len(mat), len(mat[0])
        prefix = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            row_sum = 0
            for j in range(n):
                row_sum += mat[i][j]
                prefix[i + 1][j + 1] = prefix[i][j + 1] + row_sum

        def feasible(side):
            if side == 0:
                return True
            for i in range(side, m + 1):
                for j in range(side, n + 1):
                    total = (prefix[i][j] - prefix[i - side][j]
                             - prefix[i][j - side]
                             + prefix[i - side][j - side])
                    if total <= threshold:
                        return True
            return False

        lo, hi = 0, min(m, n)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if feasible(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxSideLength(
        [[1, 1, 3, 2, 4, 3, 2],
         [1, 1, 3, 2, 4, 3, 2],
         [1, 1, 3, 2, 4, 3, 2]], 4) == 2
    assert sol.maxSideLength([[2] * 5 for _ in range(5)], 1) == 0
    print("OK")

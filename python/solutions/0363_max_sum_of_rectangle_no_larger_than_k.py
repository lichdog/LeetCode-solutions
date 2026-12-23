"""
Largest sub-rectangle sum that does not exceed k.
Approach: fix a pair of boundary rows (over the smaller dimension), compress
to column sums, and find the best subarray sum <= k with sorted prefix sums.
Time: O(min(m,n)^2 * max(m,n) log max(m,n)). Space: O(max(m,n)).
"""
from bisect import bisect_left, insort
from typing import List


class Solution:
    def maxSumSubmatrix(self, matrix: List[List[int]], k: int) -> int:
        rows, cols = len(matrix), len(matrix[0])
        transposed = rows > cols
        if transposed:
            matrix = [list(r) for r in zip(*matrix)]
            rows, cols = cols, rows
        best = float("-inf")
        for top in range(rows):
            col_sum = [0] * cols
            for bottom in range(top, rows):
                for c in range(cols):
                    col_sum[c] += matrix[bottom][c]
                seen = [0]
                prefix = 0
                for x in col_sum:
                    prefix += x
                    i = bisect_left(seen, prefix - k)
                    if i < len(seen):
                        best = max(best, prefix - seen[i])
                    insort(seen, prefix)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxSumSubmatrix([[1, 0, 1], [0, -2, 3]], 2) == 2
    assert sol.maxSumSubmatrix([[2, 2, -1]], 3) == 3
    print("OK")

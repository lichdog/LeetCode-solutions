"""
Number of submatrices whose elements sum to target.
Approach: compress between pairs of rows into column sums, then count subarrays with the target sum via prefix counts.
Time: O(rows^2 * cols). Space: O(cols).
"""
from collections import Counter
from typing import List


class Solution:
    def numSubmatrixSumTarget(self, matrix: List[List[int]], target: int) -> int:
        rows, cols = len(matrix), len(matrix[0])
        total = 0
        for top in range(rows):
            col_sums = [0] * cols
            for bottom in range(top, rows):
                for c in range(cols):
                    col_sums[c] += matrix[bottom][c]
                counts = Counter({0: 1})
                prefix = 0
                for s in col_sums:
                    prefix += s
                    total += counts[prefix - target]
                    counts[prefix] += 1
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.numSubmatrixSumTarget([[0, 1, 0], [1, 1, 1], [0, 1, 0]], 0) == 4
    assert sol.numSubmatrixSumTarget([[1, -1], [-1, 1]], 0) == 5
    assert sol.numSubmatrixSumTarget([[904]], 0) == 0
    print("OK")

"""
Summary: In a binary matrix, find the area of the largest square of ones.
Approach: dp[j] is the side of the largest all-one square ending at the
current cell, derived from the minima of left, above, and diagonal values.
Complexity: O(mn) time, O(n) space.
"""
from typing import List

class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        if not matrix or not matrix[0]:
            return 0
        n = len(matrix[0])
        dp = [0] * (n + 1)
        best = 0
        for row in matrix:
            prev = 0
            for j, cell in enumerate(row, 1):
                cur = dp[j]
                if cell == "1":
                    dp[j] = min(dp[j], dp[j - 1], prev) + 1
                    best = max(best, dp[j])
                else:
                    dp[j] = 0
                prev = cur
        return best * best

if __name__ == "__main__":
    s = Solution()
    assert s.maximalSquare([["1", "0", "1", "0", "0"], ["1", "0", "1", "1", "1"], ["1", "1", "1", "1", "1"], ["1", "0", "0", "1", "0"]]) == 4
    assert s.maximalSquare([["0", "1"], ["1", "0"]]) == 1
    assert s.maximalSquare([["0"]]) == 0
    print("OK")

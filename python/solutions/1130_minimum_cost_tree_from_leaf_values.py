"""
Build a binary tree whose leaves, left to right, are the given values;
each internal node costs the product of the largest leaves in its two
subtrees. Minimise the total cost.
Approach: interval DP: dp[i][j] tries every split, adding the product of
the two sides' maxima; range maxima are precomputed.
Time: O(n^3). Space: O(n^2).
"""
from typing import List


class Solution:
    def mctFromLeafValues(self, arr: List[int]) -> int:
        n = len(arr)
        mx = [[0] * n for _ in range(n)]
        for i in range(n):
            best = 0
            for j in range(i, n):
                best = max(best, arr[j])
                mx[i][j] = best
        dp = [[0] * n for _ in range(n)]
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                dp[i][j] = min(
                    dp[i][k] + dp[k + 1][j] + mx[i][k] * mx[k + 1][j]
                    for k in range(i, j))
        return dp[0][n - 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.mctFromLeafValues([6, 2, 4]) == 32
    assert sol.mctFromLeafValues([4, 11]) == 44
    print("OK")

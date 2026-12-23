"""
Minimum total score triangulating a convex polygon; each triangle scores the product of its vertex values.
Approach: interval DP choosing the third vertex of the triangle on each edge.
Time: O(n^3). Space: O(n^2).
"""
from typing import List


class Solution:
    def minScoreTriangulation(self, values: List[int]) -> int:
        n = len(values)
        dp = [[0] * n for _ in range(n)]
        for length in range(3, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                dp[i][j] = min(dp[i][k] + dp[k][j] + values[i] * values[k] * values[j]
                               for k in range(i + 1, j))
        return dp[0][n - 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.minScoreTriangulation([1, 2, 3]) == 6
    assert sol.minScoreTriangulation([3, 7, 4, 5]) == 144
    assert sol.minScoreTriangulation([1, 3, 1, 4, 1, 5]) == 13
    print("OK")

"""
Maximum coins from bursting every balloon, each paying left * itself * right.
Approach: interval DP choosing which balloon bursts last in each open interval, with sentinel 1s at both ends.
Time: O(n^3). Space: O(n^2).
"""
from typing import List


class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        vals = [1] + nums + [1]
        n = len(vals)
        dp = [[0] * n for _ in range(n)]
        for length in range(2, n):
            for left in range(n - length):
                right = left + length
                dp[left][right] = max(
                    dp[left][k] + vals[left] * vals[k] * vals[right] + dp[k][right]
                    for k in range(left + 1, right))
        return dp[0][n - 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxCoins([3, 1, 5, 8]) == 167
    assert sol.maxCoins([1, 5]) == 10
    print("OK")

"""
Start at index 0 of an array; each step move left, right, or stay
(without leaving the array). Count ways to be back at index 0 after
exactly the given steps, modulo 1e9+7.
Approach: DP over position after each step; positions beyond the step
count are unreachable, so cap the width at min(arrLen, steps//2 + 1).
Time: O(steps^2). Space: O(steps).
"""
from typing import List


class Solution:
    def numWays(self, steps: int, arrLen: int) -> int:
        mod = 10 ** 9 + 7
        width = min(arrLen, steps // 2 + 1)
        dp = [0] * width
        dp[0] = 1
        for _ in range(steps):
            new = [0] * width
            for i, ways in enumerate(dp):
                if ways:
                    new[i] = (new[i] + ways) % mod
                    if i > 0:
                        new[i - 1] = (new[i - 1] + ways) % mod
                    if i + 1 < width:
                        new[i + 1] = (new[i + 1] + ways) % mod
            dp = new
        return dp[0]


if __name__ == "__main__":
    sol = Solution()
    assert sol.numWays(3, 2) == 4
    assert sol.numWays(2, 4) == 2
    assert sol.numWays(4, 2) == 8
    print("OK")

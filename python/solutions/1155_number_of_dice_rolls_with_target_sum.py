"""
Roll n dice each with k faces numbered 1..k; count the outcomes whose
sum is target, modulo 1e9+7.
Approach: DP over dice and running sum, convolving with one die at a
time using a sliding window over the previous row.
Time: O(n * target). Space: O(target).
"""


class Solution:
    def numRollsToTarget(self, n: int, k: int, target: int) -> int:
        mod = 10 ** 9 + 7
        dp = [0] * (target + 1)
        dp[0] = 1
        for _ in range(n):
            new = [0] * (target + 1)
            window = 0
            for s in range(1, target + 1):
                window += dp[s - 1]
                if s - k - 1 >= 0:
                    window -= dp[s - k - 1]
                new[s] = window % mod
            dp = new
        return dp[target]


if __name__ == "__main__":
    sol = Solution()
    assert sol.numRollsToTarget(1, 6, 3) == 1
    assert sol.numRollsToTarget(2, 6, 7) == 6
    assert sol.numRollsToTarget(2, 6, 12) == 1
    print("OK")

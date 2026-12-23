"""
Minimum money that guarantees finding a picked number in [1, n] when a wrong
guess of x costs x.
Approach: interval DP; for each first guess take its cost plus the worse side,
minimised over guesses, filling intervals by increasing length.
Time: O(n^3). Space: O(n^2).
"""


class Solution:
    def getMoneyAmount(self, n: int) -> int:
        dp = [[0] * (n + 2) for _ in range(n + 2)]
        for length in range(2, n + 1):
            for lo in range(1, n - length + 2):
                hi = lo + length - 1
                dp[lo][hi] = min(
                    x + max(dp[lo][x - 1], dp[x + 1][hi]) for x in range(lo, hi + 1)
                )
        return dp[1][n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.getMoneyAmount(10) == 16
    assert sol.getMoneyAmount(1) == 0
    assert sol.getMoneyAmount(2) == 1
    print("OK")

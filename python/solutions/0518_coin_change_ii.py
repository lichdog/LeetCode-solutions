"""
Summary: Count combinations of given coin denominations summing to an amount,
with unlimited coins of each kind.
Approach: Unbounded knapsack counting: iterate coins outer, amounts inner, so
each combination is counted once regardless of order.
Time: O(amount * len(coins)). Space: O(amount).
"""
from typing import List


class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [0] * (amount + 1)
        dp[0] = 1
        for coin in coins:
            for a in range(coin, amount + 1):
                dp[a] += dp[a - coin]
        return dp[amount]


if __name__ == "__main__":
    s = Solution()
    assert s.change(5, [1, 2, 5]) == 4
    assert s.change(3, [2]) == 0
    assert s.change(10, [10]) == 1
    print("OK")

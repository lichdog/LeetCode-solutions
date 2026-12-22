"""
Summary: Make amount from unlimited coins of given denominations using as
few coins as possible, or report impossible.
Approach: dp[a] is the fewest coins for amount a; build upward trying each
coin as the last one used.
Complexity: O(amount * len(coins)) time, O(amount) space.
"""
from typing import List

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        inf = amount + 1
        dp = [inf] * (amount + 1)
        dp[0] = 0
        for a in range(1, amount + 1):
            for c in coins:
                if c <= a:
                    dp[a] = min(dp[a], dp[a - c] + 1)
        return dp[amount] if dp[amount] != inf else -1

if __name__ == "__main__":
    s = Solution()
    assert s.coinChange([1, 2, 5], 11) == 3
    assert s.coinChange([2], 3) == -1
    assert s.coinChange([1], 0) == 0
    print("OK")

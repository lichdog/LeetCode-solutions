"""
Summary: Maximise profit with at most k buy-sell transactions, holding at
most one share at a time.
Approach: If k is large enough for every rise, sum all positive daily
gains. Otherwise track buy/sell balances for each transaction count.
Complexity: O(nk) time, O(k) space.
"""
from typing import List

class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        n = len(prices)
        if k >= n // 2:
            return sum(max(0, prices[i + 1] - prices[i]) for i in range(n - 1))
        buy = [float("-inf")] * (k + 1)
        sell = [0] * (k + 1)
        for p in prices:
            for t in range(1, k + 1):
                buy[t] = max(buy[t], sell[t - 1] - p)
                sell[t] = max(sell[t], buy[t] + p)
        return sell[k]

if __name__ == "__main__":
    s = Solution()
    assert s.maxProfit(2, [2, 4, 1]) == 2
    assert s.maxProfit(2, [3, 2, 6, 5, 0, 3]) == 7
    print("OK")

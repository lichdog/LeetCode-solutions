"""
Summary: Maximise profit with at most two buy-sell transactions, holding at
most one share at a time.
Approach: Track four states: best balance after first buy, first sell,
second buy, and second sell; update them for each price.
Complexity: O(n) time, O(1) space.
"""
from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy1 = buy2 = float("-inf")
        sell1 = sell2 = 0
        for p in prices:
            buy1 = max(buy1, -p)
            sell1 = max(sell1, buy1 + p)
            buy2 = max(buy2, sell1 - p)
            sell2 = max(sell2, buy2 + p)
        return sell2

if __name__ == "__main__":
    s = Solution()
    assert s.maxProfit([3, 3, 5, 0, 0, 3, 1, 4]) == 6
    assert s.maxProfit([1, 2, 3, 4, 5]) == 4
    assert s.maxProfit([7, 6, 4, 3, 1]) == 0
    print("OK")

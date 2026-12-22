"""
Max stock profit with unlimited trades but a one-day cooldown after each sale.
Approach: DP over three states per day: holding, just sold (cooling down), and free to buy.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        hold = float("-inf")  # holding a share
        sold = 0              # sold today, cooling down tomorrow
        rest = 0              # free to buy
        for price in prices:
            hold, sold, rest = (max(hold, rest - price),
                                hold + price,
                                max(rest, sold))
        return max(sold, rest)


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxProfit([1, 2, 3, 0, 2]) == 3
    assert sol.maxProfit([1]) == 0
    print("OK")

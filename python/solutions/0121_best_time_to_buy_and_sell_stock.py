"""
Best single buy-then-sell profit from daily prices.
Approach: track cheapest price so far and best gap to today.
Time O(n), Space O(1).
"""
from typing import List
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low=float("inf"); best=0
        for p in prices:
            low=min(low,p); best=max(best,p-low)
        return best
if __name__ == "__main__":
    s=Solution()
    assert s.maxProfit([7,1,5,3,6,4])==5
    assert s.maxProfit([7,6,4,3,1])==0
    print("OK")

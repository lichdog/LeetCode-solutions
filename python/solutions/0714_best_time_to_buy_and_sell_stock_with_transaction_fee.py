"""
Max profit with unlimited trades and a fee per completed sale.
Approach: DP with cash/hold states.
Time: O(n). Space: O(1).
"""
from typing import List
class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        cash=0; hold=-prices[0]
        for p in prices[1:]:
            cash=max(cash,hold+p-fee)
            hold=max(hold,cash-p)
        return cash
if __name__=="__main__":
    s=Solution()
    assert s.maxProfit([1,3,2,8,4,9],2)==8
    assert s.maxProfit([1,3,7,5,10,3],3)==6
    print("OK")

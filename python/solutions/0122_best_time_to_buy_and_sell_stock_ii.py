"""
Best profit with unlimited transactions, one share at a time.
Approach: sum every positive day-to-day rise, equivalent to riding each climb.
Time O(n), Space O(1).
"""
from typing import List
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        return sum(max(0,b-a) for a,b in zip(prices,prices[1:]))
if __name__ == "__main__":
    s=Solution()
    assert s.maxProfit([7,1,5,3,6,4])==7
    assert s.maxProfit([1,2,3,4,5])==4
    assert s.maxProfit([7,6,4,3,1])==0
    print("OK")

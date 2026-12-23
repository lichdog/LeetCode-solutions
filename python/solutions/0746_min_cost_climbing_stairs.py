"""
Cheapest climb to top stepping one or two stairs, paying step costs.
Approach: DP with two rolling values.
Time: O(n). Space: O(1).
"""
from typing import List
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        a=b=0
        for c in cost: a,b=b,min(b,a)+c
        return min(a,b)
if __name__=="__main__":
    s=Solution()
    assert s.minCostClimbingStairs([10,15,20])==15
    assert s.minCostClimbingStairs([1,100,1,1,1,100,1,1,100,1])==6
    print("OK")

"""
Deleting a value earns its total but removes neighbours.
Approach: aggregate points per value, house-robber DP over value range.
Time: O(n + max). Space: O(max).
"""
from collections import Counter
from typing import List
class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        pts=Counter(nums); prev2=prev1=0
        for v in range(max(nums)+1):
            prev2,prev1=prev1,max(prev1,prev2+v*pts[v])
        return prev1
if __name__=="__main__":
    s=Solution()
    assert s.deleteAndEarn([3,4,2])==6
    assert s.deleteAndEarn([2,2,3,3,3,4])==9
    print("OK")

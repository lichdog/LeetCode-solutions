"""
First index where left sum equals right sum, else -1.
Approach: running left sum against total.
Time: O(n). Space: O(1).
"""
from typing import List
class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total=sum(nums); left=0
        for i,x in enumerate(nums):
            if left==total-left-x: return i
            left+=x
        return -1
if __name__=="__main__":
    s=Solution()
    assert s.pivotIndex([1,7,3,6,5,6])==3
    assert s.pivotIndex([1,2,3])==-1
    assert s.pivotIndex([2,1,-1])==0
    print("OK")

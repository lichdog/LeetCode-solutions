"""
Count subarrays whose product is below k (positive values).
Approach: sliding window; each right end adds window length.
Time: O(n). Space: O(1).
"""
from typing import List
class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        if k<=1: return 0
        prod=1; left=ans=0
        for right,x in enumerate(nums):
            prod*=x
            while prod>=k: prod//=nums[left]; left+=1
            ans+=right-left+1
        return ans
if __name__=="__main__":
    s=Solution()
    assert s.numSubarrayProductLessThanK([10,5,2,6],100)==8
    assert s.numSubarrayProductLessThanK([1,2,3],0)==0
    print("OK")

"""
For each position, product of all other entries, without division.
Approach: prefix products stored in the answer, then a running suffix
product multiplied in on a backward pass.
Time O(n), Space O(1) extra besides output.
"""
from typing import List
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans=[1]*len(nums); run=1
        for i,x in enumerate(nums):
            ans[i]=run; run*=x
        run=1
        for i in range(len(nums)-1,-1,-1):
            ans[i]*=run; run*=nums[i]
        return ans
if __name__ == "__main__":
    s=Solution()
    assert s.productExceptSelf([1,2,3,4])==[24,12,8,6]
    assert s.productExceptSelf([-1,1,0,-3,3])==[0,0,9,0,0]
    print("OK")

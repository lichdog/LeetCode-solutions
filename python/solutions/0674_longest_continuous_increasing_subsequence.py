"""
Length of longest strictly increasing contiguous run.
Approach: single scan resetting run at non-increases.
Time: O(n). Space: O(1).
"""
from typing import List

class Solution:
    def findLengthOfLCIS(self, nums: List[int]) -> int:
        best=cur=1 if nums else 0
        for i in range(1,len(nums)):
            cur=cur+1 if nums[i]>nums[i-1] else 1
            best=max(best,cur)
        return best

if __name__=="__main__":
    s=Solution()
    assert s.findLengthOfLCIS([1,3,5,4,7])==3
    assert s.findLengthOfLCIS([2,2,2,2,2])==1
    print("OK")

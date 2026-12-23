"""
Longest common contiguous subarray of two arrays.
Approach: DP of common suffix length ending at each pair.
Time: O(mn). Space: O(n).
"""
from typing import List
class Solution:
    def findLength(self, nums1: List[int], nums2: List[int]) -> int:
        dp=[0]*(len(nums2)+1); best=0
        for a in nums1:
            prev=0
            for j,b in enumerate(nums2,1):
                cur=dp[j]
                dp[j]=prev+1 if a==b else 0
                best=max(best,dp[j]); prev=cur
        return best
if __name__=="__main__":
    s=Solution()
    assert s.findLength([1,2,3,2,1],[3,2,1,4,7])==3
    assert s.findLength([0,0,0,0,0],[0,0,0,0,0])==5
    print("OK")

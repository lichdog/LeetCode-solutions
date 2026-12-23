"""
How many strictly increasing subsequences have maximum length.
Approach: DP of best length and count ending at each position.
Time: O(n^2). Space: O(n).
"""
from typing import List

class Solution:
    def findNumberOfLIS(self, nums: List[int]) -> int:
        length=[1]*len(nums); count=[1]*len(nums)
        for i in range(len(nums)):
            for j in range(i):
                if nums[j]<nums[i]:
                    if length[j]+1>length[i]: length[i]=length[j]+1; count[i]=count[j]
                    elif length[j]+1==length[i]: count[i]+=count[j]
        best=max(length)
        return sum(c for l,c in zip(length,count) if l==best)

if __name__=="__main__":
    s=Solution()
    assert s.findNumberOfLIS([1,3,5,4,7])==2
    assert s.findNumberOfLIS([2,2,2,2,2])==5
    print("OK")

"""
Shortest subarray with same degree (max frequency) as whole array.
Approach: first/last index and count per value.
Time: O(n). Space: O(n).
"""
from typing import List
class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        first={}; last={}; cnt={}
        for i,x in enumerate(nums):
            first.setdefault(x,i); last[x]=i; cnt[x]=cnt.get(x,0)+1
        deg=max(cnt.values())
        return min(last[x]-first[x]+1 for x in cnt if cnt[x]==deg)
if __name__=="__main__":
    s=Solution()
    assert s.findShortestSubArray([1,2,2,3,1])==2
    assert s.findShortestSubArray([1,2,2,3,1,4,2])==6
    print("OK")

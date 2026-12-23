"""
Index of maximum if it is at least twice every other element, else -1.
Approach: track largest and second largest.
Time: O(n). Space: O(1).
"""
from typing import List
class Solution:
    def dominantIndex(self, nums: List[int]) -> int:
        idx=max(range(len(nums)),key=lambda i:nums[i])
        return idx if all(nums[idx]>=2*x for i,x in enumerate(nums) if i!=idx) else -1
if __name__=="__main__":
    s=Solution()
    assert s.dominantIndex([3,6,1,0])==1
    assert s.dominantIndex([1,2,3,4])==-1
    print("OK")

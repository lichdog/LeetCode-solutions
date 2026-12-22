"""
Water trapped between bars of given heights after rain.
Approach: two pointers; the side with the lower running maximum decides
its water level, then that pointer steps inward.
Time O(n), Space O(1).
"""
from typing import List
class Solution:
    def trap(self, height: List[int]) -> int:
        lo,hi=0,len(height)-1; lmax=rmax=water=0
        while lo<hi:
            if height[lo]<height[hi]:
                lmax=max(lmax,height[lo]); water+=lmax-height[lo]; lo+=1
            else:
                rmax=max(rmax,height[hi]); water+=rmax-height[hi]; hi-=1
        return water
if __name__ == "__main__":
    s=Solution()
    assert s.trap([0,1,0,2,1,0,1,3,2,1,2,1])==6
    assert s.trap([4,2,0,3,2,5])==9
    print("OK")

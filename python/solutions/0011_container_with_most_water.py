"""
Two vertical lines plus the x-axis form a container; maximise held water.
Approach: start widest, repeatedly move the shorter wall inward since it
caps the height and only a taller wall can help.
Time O(n), Space O(1).
"""
from typing import List
class Solution:
    def maxArea(self, height: List[int]) -> int:
        lo,hi=0,len(height)-1; best=0
        while lo<hi:
            best=max(best,min(height[lo],height[hi])*(hi-lo))
            if height[lo]<height[hi]: lo+=1
            else: hi-=1
        return best
if __name__ == "__main__":
    s=Solution()
    assert s.maxArea([1,8,6,2,5,4,8,3,7])==49
    assert s.maxArea([1,1])==1
    print("OK")

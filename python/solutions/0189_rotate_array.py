"""
Rotate an array right by k positions, in place.
Approach: reverse everything, then reverse each of the two segments.
Time O(n), Space O(1).
"""
from typing import List
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n=len(nums)
        if n==0: return
        k%=n
        def rev(lo,hi):
            while lo<hi:
                nums[lo],nums[hi]=nums[hi],nums[lo]; lo+=1; hi-=1
        rev(0,n-1); rev(0,k-1); rev(k,n-1)
if __name__ == "__main__":
    s=Solution()
    a=[1,2,3,4,5,6,7]; s.rotate(a,3); assert a==[5,6,7,1,2,3,4]
    a=[-1,-100,3,99]; s.rotate(a,2); assert a==[3,99,-1,-100]
    print("OK")

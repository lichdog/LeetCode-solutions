"""
Index of the peak of a mountain array.
Approach: binary search on whether the slope at mid is rising.
Time: O(log n). Space: O(1).
"""
from typing import List


class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:
        lo, hi = 0, len(arr) - 1
        while lo < hi:
            mid = (lo + hi)//2
            if arr[mid] < arr[mid+1]:
                lo = mid + 1
            else:
                hi = mid
        return lo


if __name__ == "__main__":
    s = Solution()
    assert s.peakIndexInMountainArray([0,1,0]) == 1
    assert s.peakIndexInMountainArray([0,2,1,0]) == 1
    assert s.peakIndexInMountainArray([0,10,5,2]) == 1
    print("OK")

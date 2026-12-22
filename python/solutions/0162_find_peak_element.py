"""
162. Find Peak Element (Medium) - Binary Search
Summary: Index of any element greater than its neighbours
(boundaries count as -infinity).
Approach: Binary search uphill: if nums[mid] < nums[mid+1] a peak
lies to the right, else at mid or left.
Complexity: O(log n) time, O(1) space.
"""
from typing import List

class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < nums[mid + 1]:
                lo = mid + 1
            else:
                hi = mid
        return lo

if __name__ == "__main__":
    s = Solution()
    assert s.findPeakElement([1,2,3,1]) == 2
    assert s.findPeakElement([1,2,1,3,5,6,4]) in (1, 5)
    print("OK")

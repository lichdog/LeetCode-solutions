"""
153. Find Minimum in Rotated Sorted Array (Medium) - Binary Search
Summary: Minimum of a rotated sorted array of distinct values.
Approach: Compare mid with right end: if nums[mid] > nums[hi] the
rotation point (minimum) is right of mid, else at mid or left.
Complexity: O(log n) time, O(1) space.
"""
from typing import List

class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return nums[lo]

if __name__ == "__main__":
    s = Solution()
    assert s.findMin([3,4,5,1,2]) == 1
    assert s.findMin([4,5,6,7,0,1,2]) == 0
    assert s.findMin([11,13,15,17]) == 11
    print("OK")

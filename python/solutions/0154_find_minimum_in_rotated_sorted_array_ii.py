"""
Minimum of a rotated non-decreasing array that may contain duplicates.
Approach: binary search against the right end; when the middle equals
the right end the minimum could be on either side, so just shrink
the right end by one (the worst case degrades to linear).
Time: O(n) worst case, O(log n) typical. Space: O(1).
"""
from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            elif nums[mid] < nums[hi]:
                hi = mid
            else:
                hi -= 1
        return nums[lo]


if __name__ == "__main__":
    sol = Solution()
    assert sol.findMin([1, 3, 5]) == 1
    assert sol.findMin([2, 2, 2, 0, 1]) == 0
    print("OK")

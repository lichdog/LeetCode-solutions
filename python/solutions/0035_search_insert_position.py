"""
35. Search Insert Position (Easy) - Binary Search
Summary: Index of target in sorted array, or where it would insert.
Approach: Lower-bound binary search: first index with value >= target.
Complexity: O(log n) time, O(1) space.
"""
from typing import List

class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid
        return lo

if __name__ == "__main__":
    s = Solution()
    assert s.searchInsert([1,3,5,6], 5) == 2
    assert s.searchInsert([1,3,5,6], 2) == 1
    assert s.searchInsert([1,3,5,6], 7) == 4
    print("OK")

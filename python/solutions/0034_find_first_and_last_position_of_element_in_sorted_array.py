"""
34. Find First and Last Position of Element in Sorted Array (Medium)
- Binary Search
Summary: Starting and ending index of target in sorted array.
Approach: Two lower-bound searches: first >= target, and first
> target minus one; verify presence.
Complexity: O(log n) time, O(1) space.
"""
from typing import List

class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def bound(value):
            lo, hi = 0, len(nums)
            while lo < hi:
                mid = (lo + hi) // 2
                if nums[mid] < value:
                    lo = mid + 1
                else:
                    hi = mid
            return lo
        first = bound(target)
        if first == len(nums) or nums[first] != target:
            return [-1, -1]
        return [first, bound(target + 1) - 1]

if __name__ == "__main__":
    s = Solution()
    assert s.searchRange([5,7,7,8,8,10], 8) == [3,4]
    assert s.searchRange([5,7,7,8,8,10], 6) == [-1,-1]
    assert s.searchRange([], 0) == [-1,-1]
    print("OK")

"""
Check whether a target exists in a rotated sorted array that may contain duplicates.
Approach: binary search; when ends and middle are equal, shrink both ends, else discard the unsorted half.
Time: O(log n) average, O(n) worst case with many duplicates. Space: O(1).
"""
from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return True
            if nums[lo] == nums[mid] == nums[hi]:
                lo += 1
                hi -= 1
            elif nums[lo] <= nums[mid]:
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.search([2, 5, 6, 0, 0, 1, 2], 0) is True
    assert sol.search([2, 5, 6, 0, 0, 1, 2], 3) is False
    print("OK")

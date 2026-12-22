"""
Sort an array of 0s, 1s, and 2s in place in a single pass.
Approach: Dutch national flag with three pointers bounding the 0, unknown, and 2 regions.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def sortColors(self, nums: List[int]) -> None:
        lo = mid = 0
        hi = len(nums) - 1
        while mid <= hi:
            if nums[mid] == 0:
                nums[lo], nums[mid] = nums[mid], nums[lo]
                lo += 1
                mid += 1
            elif nums[mid] == 2:
                nums[mid], nums[hi] = nums[hi], nums[mid]
                hi -= 1
            else:
                mid += 1


if __name__ == "__main__":
    sol = Solution()
    for given, expected in [([2, 0, 2, 1, 1, 0], [0, 0, 1, 1, 2, 2]), ([2, 0, 1], [0, 1, 2])]:
        sol.sortColors(given)
        assert given == expected
    print("OK")

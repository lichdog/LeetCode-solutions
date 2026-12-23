"""
Summary: Length of the shortest subarray whose sorting sorts the whole array.
Approach: Scan from both ends tracking running max/min to find the outermost
positions that are out of place.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def findUnsortedSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        lo, hi = -1, -2
        running_max = float("-inf")
        running_min = float("inf")
        for i in range(n):
            running_max = max(running_max, nums[i])
            if nums[i] < running_max:
                hi = i
            running_min = min(running_min, nums[n - 1 - i])
            if nums[n - 1 - i] > running_min:
                lo = n - 1 - i
        return hi - lo + 1


if __name__ == "__main__":
    s = Solution()
    assert s.findUnsortedSubarray([2, 6, 4, 8, 10, 9, 15]) == 5
    assert s.findUnsortedSubarray([1, 2, 3, 4]) == 0
    assert s.findUnsortedSubarray([1]) == 0
    print("OK")

"""
Longest run of 1s obtainable after deleting exactly one element.
Approach: sliding window allowing at most one zero; answer excludes it.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        left = zeros = best = 0
        for right, x in enumerate(nums):
            zeros += x == 0
            while zeros > 1:
                zeros -= nums[left] == 0
                left += 1
            best = max(best, right - left)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.longestSubarray([1, 1, 0, 1]) == 3
    assert s.longestSubarray([0, 1, 1, 1, 0, 1, 1, 0, 1]) == 5
    assert s.longestSubarray([1, 1, 1]) == 2
    print("OK")

"""
Length of the longest subsequence whose differences alternate in sign.
Approach: greedy scan counting direction changes, ignoring flat steps.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def wiggleMaxLength(self, nums: List[int]) -> int:
        if len(nums) < 2:
            return len(nums)
        count = 1
        prev_diff = 0
        for a, b in zip(nums, nums[1:]):
            diff = b - a
            if diff and (prev_diff == 0 or (diff > 0) != (prev_diff > 0)):
                count += 1
                prev_diff = diff
        return count


if __name__ == "__main__":
    sol = Solution()
    assert sol.wiggleMaxLength([1, 7, 4, 9, 2, 5]) == 6
    assert sol.wiggleMaxLength([1, 17, 5, 10, 13, 15, 10, 5, 16, 8]) == 7
    assert sol.wiggleMaxLength([1, 2, 3, 4, 5, 6, 7, 8, 9]) == 2
    print("OK")

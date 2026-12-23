"""
Number of contiguous subarrays of length at least three forming an arithmetic
progression.
Approach: track the current run of equal differences; a run of length L adds
L - 2 new slices ending at each position.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def numberOfArithmeticSlices(self, nums: List[int]) -> int:
        total = run = 0
        for i in range(2, len(nums)):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                run += 1
                total += run
            else:
                run = 0
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.numberOfArithmeticSlices([1, 2, 3, 4]) == 3
    assert sol.numberOfArithmeticSlices([1]) == 0
    print("OK")

"""
Most money robbable from houses in a circle, no two adjacent.
Approach: the first and last houses cannot both be taken, so solve
the straight-line version twice -- excluding the last house, then
excluding the first -- and take the better.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        return max(self._rob_line(nums[:-1]), self._rob_line(nums[1:]))

    def _rob_line(self, nums: List[int]) -> int:
        prev2 = prev1 = 0
        for x in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + x)
        return prev1


if __name__ == "__main__":
    sol = Solution()
    assert sol.rob([2, 3, 2]) == 3
    assert sol.rob([1, 2, 3, 1]) == 4
    assert sol.rob([1, 2, 3]) == 3
    print("OK")

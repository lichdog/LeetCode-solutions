"""
Largest product of any non-empty contiguous subarray.
Approach: track both the largest and smallest product ending at the
current position, since multiplying by a negative swaps their roles.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        best = cur_max = cur_min = nums[0]
        for x in nums[1:]:
            candidates = (x, cur_max * x, cur_min * x)
            cur_max, cur_min = max(candidates), min(candidates)
            best = max(best, cur_max)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxProduct([2, 3, -2, 4]) == 6
    assert sol.maxProduct([-2, 0, -1]) == 0
    print("OK")

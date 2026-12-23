"""
Widest pair i < j with nums[i] <= nums[j].
Approach: decreasing stack of candidate left indices, then scan from the right popping satisfied candidates.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def maxWidthRamp(self, nums: List[int]) -> int:
        stack = []
        for i, x in enumerate(nums):
            if not stack or nums[stack[-1]] > x:
                stack.append(i)
        best = 0
        for j in range(len(nums) - 1, -1, -1):
            while stack and nums[stack[-1]] <= nums[j]:
                best = max(best, j - stack.pop())
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxWidthRamp([6, 0, 8, 2, 1, 5]) == 4
    assert sol.maxWidthRamp([9, 8, 1, 0, 1, 9, 4, 0, 4, 1]) == 7
    print("OK")

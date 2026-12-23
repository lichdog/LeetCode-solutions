"""
Moves to equalise an array when a move increments all but one element.
Approach: incrementing all but one is the same as decrementing the odd one
out relative to the rest, so the answer is sum minus n times the minimum.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def minMoves(self, nums: List[int]) -> int:
        return sum(nums) - len(nums) * min(nums)


if __name__ == "__main__":
    sol = Solution()
    assert sol.minMoves([1, 2, 3]) == 3
    assert sol.minMoves([1, 1, 1]) == 0
    print("OK")

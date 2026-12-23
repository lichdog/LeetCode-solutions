"""
Squares of a sorted array, themselves sorted.
Approach: two pointers taking the larger absolute value into the back of the result.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        out = [0] * len(nums)
        lo, hi = 0, len(nums) - 1
        for pos in range(len(nums) - 1, -1, -1):
            if abs(nums[lo]) > abs(nums[hi]):
                out[pos] = nums[lo] ** 2
                lo += 1
            else:
                out[pos] = nums[hi] ** 2
                hi -= 1
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sol.sortedSquares([-4, -1, 0, 3, 10]) == [0, 1, 9, 16, 100]
    assert sol.sortedSquares([-7, -3, 2, 3, 11]) == [4, 9, 9, 49, 121]
    print("OK")

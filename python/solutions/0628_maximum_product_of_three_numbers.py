"""
Summary: Maximum product of any three numbers in an array.
Approach: After sorting, the answer is either the three largest, or the two
most negative times the largest.
Time: O(n log n). Space: O(n) for the sort.
"""
from typing import List


class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        nums = sorted(nums)
        return max(nums[-1] * nums[-2] * nums[-3],
                   nums[0] * nums[1] * nums[-1])


if __name__ == "__main__":
    s = Solution()
    assert s.maximumProduct([1, 2, 3]) == 6
    assert s.maximumProduct([1, 2, 3, 4]) == 24
    assert s.maximumProduct([-1, -2, -3]) == -6
    print("OK")

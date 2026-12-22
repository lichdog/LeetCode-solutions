"""
Rearrange a list in place into its next lexicographic permutation, wrapping to sorted order.
Approach: find the rightmost ascent, swap with the smallest larger element to its right, reverse the suffix.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        i = len(nums) - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i >= 0:
            j = len(nums) - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        nums[i + 1:] = reversed(nums[i + 1:])


if __name__ == "__main__":
    sol = Solution()
    for given, expected in [([1, 2, 3], [1, 3, 2]), ([3, 2, 1], [1, 2, 3]), ([1, 1, 5], [1, 5, 1])]:
        sol.nextPermutation(given)
        assert given == expected
    print("OK")

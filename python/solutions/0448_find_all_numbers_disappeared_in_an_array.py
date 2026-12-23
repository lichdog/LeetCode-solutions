"""
Values in [1, n] missing from an array of length n.
Approach: negate nums[value - 1] for each value seen; indices still positive
afterwards are the missing values.
Time: O(n). Space: O(1) besides the output.
"""
from typing import List


class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        for x in nums:
            idx = abs(x) - 1
            if nums[idx] > 0:
                nums[idx] = -nums[idx]
        return [i + 1 for i, x in enumerate(nums) if x > 0]


if __name__ == "__main__":
    sol = Solution()
    assert sol.findDisappearedNumbers([4, 3, 2, 7, 8, 2, 3, 1]) == [5, 6]
    assert sol.findDisappearedNumbers([1, 1]) == [2]
    print("OK")

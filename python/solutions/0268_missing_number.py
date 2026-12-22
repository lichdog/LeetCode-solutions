"""
The one number missing from a list holding n distinct values
drawn from 0 through n.
Approach: XOR every index and every value; pairs cancel, leaving
the missing number.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        missing = len(nums)
        for i, x in enumerate(nums):
            missing ^= i ^ x
        return missing


if __name__ == "__main__":
    sol = Solution()
    assert sol.missingNumber([3, 0, 1]) == 2
    assert sol.missingNumber([0, 1]) == 2
    assert sol.missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    print("OK")

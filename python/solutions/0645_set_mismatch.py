"""
Summary: An array of 1..n has one value duplicated and one missing; find both.
Approach: Compare actual sum and sum of squares with the expected totals and
solve for the duplicated and missing values.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        n = len(nums)
        diff = sum(nums) - n * (n + 1) // 2            # dup - missing
        sq = sum(x * x for x in nums) - n * (n + 1) * (2 * n + 1) // 6
        total = sq // diff                             # dup + missing
        return [(diff + total) // 2, (total - diff) // 2]


if __name__ == "__main__":
    s = Solution()
    assert s.findErrorNums([1, 2, 2, 4]) == [2, 3]
    assert s.findErrorNums([1, 1]) == [1, 2]
    print("OK")

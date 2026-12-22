"""
Arrange non-negative integers to form the largest possible number.
Approach: sort the decimal strings so that a precedes b exactly when
a+b is larger than b+a, then concatenate (collapsing all-zero input).
Time: O(n log n * L). Space: O(n * L).
"""
from functools import cmp_to_key
from typing import List


class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        parts = [str(x) for x in nums]
        parts.sort(key=cmp_to_key(lambda a, b: (a + b < b + a) - (a + b > b + a)))
        result = "".join(parts)
        return "0" if result[0] == "0" else result


if __name__ == "__main__":
    sol = Solution()
    assert sol.largestNumber([10, 2]) == "210"
    assert sol.largestNumber([3, 30, 34, 5, 9]) == "9534330"
    print("OK")

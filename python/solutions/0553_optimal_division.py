"""
Summary: Parenthesise a division chain of positive integers to maximise its
value, returning the expression.
Approach: The first number is always the numerator and the second always in
the denominator; dividing by everything after the second maximises the result,
so wrap the tail in one pair of parentheses.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def optimalDivision(self, nums: List[int]) -> str:
        if len(nums) == 1:
            return str(nums[0])
        if len(nums) == 2:
            return f"{nums[0]}/{nums[1]}"
        tail = "/".join(str(x) for x in nums[1:])
        return f"{nums[0]}/({tail})"


if __name__ == "__main__":
    s = Solution()
    assert s.optimalDivision([1000, 100, 10, 2]) == "1000/(100/10/2)"
    assert s.optimalDivision([2, 3, 4]) == "2/(3/4)"
    print("OK")

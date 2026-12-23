"""
Maximum over all rotations of the weighted sum sum(i * rotated[i]).
Approach: consecutive rotations differ by total - n * (element wrapping from
the end to the front), so walk the rotations with that recurrence.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def maxRotateFunction(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        value = sum(i * x for i, x in enumerate(nums))
        best = value
        for x in reversed(nums):
            value += total - n * x
            best = max(best, value)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxRotateFunction([4, 3, 2, 6]) == 26
    assert sol.maxRotateFunction([100]) == 0
    print("OK")

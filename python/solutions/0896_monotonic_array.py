"""
Is the array monotone increasing or monotone decreasing?
Approach: track whether any rise and any fall occur; both means neither.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        rise = fall = False
        for a, b in zip(nums, nums[1:]):
            rise |= b > a
            fall |= b < a
        return not (rise and fall)


if __name__ == "__main__":
    s = Solution()
    assert s.isMonotonic([1,2,2,3]) is True
    assert s.isMonotonic([6,5,4,4]) is True
    assert s.isMonotonic([1,3,2]) is False
    print("OK")

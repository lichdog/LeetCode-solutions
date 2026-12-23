"""
Maximum (nums[i]-1) * (nums[j]-1) over distinct indices.
Approach: take the two largest values.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        top = second = 0
        for x in nums:
            if x > top:
                top, second = x, top
            elif x > second:
                second = x
        return (top - 1) * (second - 1)


if __name__ == "__main__":
    s = Solution()
    assert s.maxProduct([3, 4, 5, 2]) == 12
    assert s.maxProduct([1, 5, 4, 5]) == 16
    assert s.maxProduct([3, 7]) == 12
    print("OK")

"""
Third distinct maximum, or the maximum when fewer than three distinct values.
Approach: keep the three largest distinct values seen so far in one pass.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        top = [float("-inf")] * 3
        for x in nums:
            if x in top:
                continue
            if x > top[0]:
                top = [x, top[0], top[1]]
            elif x > top[1]:
                top = [top[0], x, top[1]]
            elif x > top[2]:
                top[2] = x
        return top[2] if top[2] != float("-inf") else top[0]


if __name__ == "__main__":
    sol = Solution()
    assert sol.thirdMax([3, 2, 1]) == 1
    assert sol.thirdMax([1, 2]) == 2
    assert sol.thirdMax([2, 2, 3, 1]) == 1
    print("OK")

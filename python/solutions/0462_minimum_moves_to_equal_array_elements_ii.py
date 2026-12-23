"""
Fewest unit increments/decrements to make all elements equal.
Approach: any median minimises the sum of absolute deviations.
Time: O(n log n). Space: O(1).
"""
from typing import List


class Solution:
    def minMoves2(self, nums: List[int]) -> int:
        nums.sort()
        median = nums[len(nums) // 2]
        return sum(abs(x - median) for x in nums)


if __name__ == "__main__":
    sol = Solution()
    assert sol.minMoves2([1, 2, 3]) == 2
    assert sol.minMoves2([1, 10, 2, 9]) == 16
    print("OK")

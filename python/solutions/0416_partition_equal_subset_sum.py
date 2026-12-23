"""
Can the array be split into two subsets with equal sums?
Approach: subset-sum DP as a bitset; bit s is set when some subset sums to s,
and each number shifts the bitset by its value.
Time: O(n * sum / wordsize). Space: O(sum) bits.
"""
from typing import List


class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        reachable = 1
        for x in nums:
            reachable |= reachable << x
        return bool((reachable >> (total // 2)) & 1)


if __name__ == "__main__":
    sol = Solution()
    assert sol.canPartition([1, 5, 11, 5]) is True
    assert sol.canPartition([1, 2, 3, 5]) is False
    print("OK")

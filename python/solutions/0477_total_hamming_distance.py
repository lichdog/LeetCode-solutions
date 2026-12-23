"""
Sum of Hamming distances over all pairs in the array.
Approach: per bit position, pairs that differ are ones times zeros; add that
over all 31 positions.
Time: O(31 * n). Space: O(1).
"""
from typing import List


class Solution:
    def totalHammingDistance(self, nums: List[int]) -> int:
        total = 0
        for bit in range(31):
            ones = sum((x >> bit) & 1 for x in nums)
            total += ones * (len(nums) - ones)
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.totalHammingDistance([4, 14, 2]) == 6
    assert sol.totalHammingDistance([4, 14, 4]) == 4
    print("OK")

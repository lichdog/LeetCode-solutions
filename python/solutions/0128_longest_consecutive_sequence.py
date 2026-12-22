"""
Length of the longest run of consecutive integers present in the
array (order irrelevant, duplicates ignored).
Approach: put values in a set; only start counting at values whose
predecessor is absent, then walk upward.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        values = set(nums)
        best = 0
        for x in values:
            if x - 1 not in values:
                length = 1
                while x + length in values:
                    length += 1
                best = max(best, length)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestConsecutive([100, 4, 200, 1, 3, 2]) == 4
    assert sol.longestConsecutive(
        [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    print("OK")

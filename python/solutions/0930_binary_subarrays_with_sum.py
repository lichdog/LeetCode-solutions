"""
Count subarrays of a binary array summing to goal.
Approach: prefix sums with a frequency map of earlier prefix values.
Time: O(n). Space: O(n).
"""
from typing import List
from collections import Counter


class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        seen = Counter({0: 1})
        prefix = ans = 0
        for x in nums:
            prefix += x
            ans += seen[prefix - goal]
            seen[prefix] += 1
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.numSubarraysWithSum([1,0,1,0,1], 2) == 4
    assert s.numSubarraysWithSum([0,0,0,0,0], 0) == 15
    print("OK")

"""
Count pairs i<j with nums[i] == nums[j].
Approach: each new occurrence pairs with all previous ones of that value.
Time: O(n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        return sum(c * (c - 1) // 2 for c in Counter(nums).values())


if __name__ == "__main__":
    s = Solution()
    assert s.numIdenticalPairs([1, 2, 3, 1, 1, 3]) == 4
    assert s.numIdenticalPairs([1, 1, 1, 1]) == 6
    assert s.numIdenticalPairs([1, 2, 3]) == 0
    print("OK")

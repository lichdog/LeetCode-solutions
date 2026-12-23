"""
Summary: Longest subsequence whose maximum and minimum differ by exactly one.
Approach: Count frequencies; for each value v, combine counts of v and v+1.
Time: O(n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def findLHS(self, nums: List[int]) -> int:
        counts = Counter(nums)
        return max((counts[v] + counts[v + 1] for v in counts if v + 1 in counts),
                   default=0)


if __name__ == "__main__":
    s = Solution()
    assert s.findLHS([1, 3, 2, 2, 5, 2, 3, 7]) == 5
    assert s.findLHS([1, 2, 3, 4]) == 2
    assert s.findLHS([1, 1, 1, 1]) == 0
    print("OK")

"""
Longest subarray whose product is positive.
Approach: DP tracking lengths of best positive/negative-product suffixes.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def getMaxLen(self, nums: List[int]) -> int:
        pos = neg = best = 0
        for x in nums:
            if x == 0:
                pos = neg = 0
            elif x > 0:
                pos += 1
                neg = neg + 1 if neg else 0
            else:
                pos, neg = (neg + 1 if neg else 0), pos + 1
            best = max(best, pos)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.getMaxLen([1, -2, -3, 4]) == 4
    assert s.getMaxLen([0, 1, -2, -3, -4]) == 3
    assert s.getMaxLen([-1, -2, -3, 0, 1]) == 2
    print("OK")

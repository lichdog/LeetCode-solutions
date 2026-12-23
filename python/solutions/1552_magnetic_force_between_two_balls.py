"""
Place m balls in given baskets to maximise the minimum distance between
any two.
Approach: binary search the distance; greedy placement checks feasibility.
Time: O(n log range). Space: O(n).
"""
from typing import List


class Solution:
    def maxDistance(self, position: List[int], m: int) -> int:
        position.sort()
        def feasible(d):
            placed, last = 1, position[0]
            for x in position[1:]:
                if x - last >= d:
                    placed += 1
                    last = x
            return placed >= m
        lo, hi = 1, position[-1] - position[0]
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if feasible(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo


if __name__ == "__main__":
    s = Solution()
    assert s.maxDistance([1, 2, 3, 4, 7], 3) == 3
    assert s.maxDistance([5, 4, 3, 2, 1, 1000000000], 2) == 999999999
    print("OK")

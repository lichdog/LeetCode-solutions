"""
Minimum hourly eating speed to finish all piles within h hours (one
pile per hour at most).
Approach: binary search the speed; hours needed is monotone in speed.
Time: O(n log max pile). Space: O(1).
"""
from typing import List
import math


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)
        while lo < hi:
            mid = (lo + hi)//2
            if sum(math.ceil(p/mid) for p in piles) <= h:
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    s = Solution()
    assert s.minEatingSpeed([3,6,7,11], 8) == 4
    assert s.minEatingSpeed([30,11,23,4,20], 5) == 30
    assert s.minEatingSpeed([30,11,23,4,20], 6) == 23
    print("OK")

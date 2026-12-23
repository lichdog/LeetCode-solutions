"""
Least ship capacity that ships packages in order within the given days.
Approach: binary search capacity between max weight and total weight, greedily simulating days.
Time: O(n log total). Space: O(1).
"""
from typing import List


class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def feasible(cap):
            used, load = 1, 0
            for w in weights:
                if load + w > cap:
                    used += 1
                    load = 0
                load += w
            return used <= days

        lo, hi = max(weights), sum(weights)
        while lo < hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    assert sol.shipWithinDays([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    assert sol.shipWithinDays([3, 2, 2, 4, 1, 4], 3) == 6
    assert sol.shipWithinDays([1, 2, 3, 1, 1], 4) == 3
    print("OK")

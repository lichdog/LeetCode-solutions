"""
Earliest day by which m bouquets of k adjacent bloomed flowers can be made.
Approach: binary search the day; feasibility counts runs of bloomed flowers.
Time: O(n log max_day). Space: O(1).
"""
from typing import List


class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        if m * k > len(bloomDay):
            return -1
        def feasible(day):
            bouquets = run = 0
            for d in bloomDay:
                run = run + 1 if d <= day else 0
                if run == k:
                    bouquets += 1
                    run = 0
            return bouquets >= m
        lo, hi = min(bloomDay), max(bloomDay)
        while lo < hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    s = Solution()
    assert s.minDays([1, 10, 3, 10, 2], 3, 1) == 3
    assert s.minDays([1, 10, 3, 10, 2], 3, 2) == -1
    assert s.minDays([7, 7, 7, 7, 12, 7, 7], 2, 3) == 12
    print("OK")

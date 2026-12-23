"""
Choose a value, cap every array element at it, and make the resulting
sum as close as possible to target (smaller value on a tie).
Approach: the capped sum is monotone in the cap, so binary-search the
smallest cap reaching at least the target and compare it with its
predecessor.
Time: O(n log max). Space: O(1).
"""
from typing import List


class Solution:
    def findBestValue(self, arr: List[int], target: int) -> int:
        def capped_sum(cap):
            return sum(min(x, cap) for x in arr)

        lo, hi = 0, max(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            if capped_sum(mid) >= target:
                hi = mid
            else:
                lo = mid + 1
        if lo > 0 and abs(capped_sum(lo - 1) - target) <= abs(
                capped_sum(lo) - target):
            return lo - 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    assert sol.findBestValue([4, 9, 3], 10) == 3
    assert sol.findBestValue([2, 3, 5], 10) == 5
    assert sol.findBestValue([60864, 25176, 27249, 21296, 20204],
                             56803) == 11361
    print("OK")

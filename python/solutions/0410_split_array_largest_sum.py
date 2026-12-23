"""
Split an array into k contiguous parts minimising the largest part sum.
Approach: binary search the answer; a greedy pass counts how many parts a
candidate cap needs.
Time: O(n log sum). Space: O(1).
"""
from typing import List


class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def parts_needed(cap: int) -> int:
            parts, running = 1, 0
            for x in nums:
                if running + x > cap:
                    parts += 1
                    running = x
                else:
                    running += x
            return parts

        lo, hi = max(nums), sum(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if parts_needed(mid) <= k:
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    assert sol.splitArray([7, 2, 5, 10, 8], 2) == 18
    assert sol.splitArray([1, 2, 3, 4, 5], 2) == 9
    print("OK")

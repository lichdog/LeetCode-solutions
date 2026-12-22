"""
Count subarrays whose sum lies within [lower, upper].
Approach: merge-sort the prefix sums; while merging two sorted halves, count cross pairs whose difference falls in range with two sliding pointers.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def countRangeSum(self, nums: List[int], lower: int, upper: int) -> int:
        prefix = [0]
        for x in nums:
            prefix.append(prefix[-1] + x)

        def sort_count(lo, hi):
            if hi - lo <= 1:
                return 0
            mid = (lo + hi) // 2
            count = sort_count(lo, mid) + sort_count(mid, hi)
            j = k = mid
            for i in range(lo, mid):
                while j < hi and prefix[j] - prefix[i] < lower:
                    j += 1
                while k < hi and prefix[k] - prefix[i] <= upper:
                    k += 1
                count += k - j
            prefix[lo:hi] = sorted(prefix[lo:hi])
            return count

        return sort_count(0, len(prefix))


if __name__ == "__main__":
    sol = Solution()
    assert sol.countRangeSum([-2, 5, -1], -2, 2) == 3
    assert sol.countRangeSum([0], 0, 0) == 1
    print("OK")

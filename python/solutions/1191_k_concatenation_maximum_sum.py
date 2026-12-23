"""
Concatenate the array to itself k times; return the maximum subarray
sum (empty subarray allowed), modulo 1e9+7.
Approach: Kadane on one copy covers k=1; for larger k the best either
lies in two copies or spans whole middle copies, combining the best
suffix and prefix with (k-2) copies of the total when it is positive.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def kConcatenationMaxSum(self, arr: List[int], k: int) -> int:
        def kadane(values):
            best = cur = 0
            for x in values:
                cur = max(0, cur + x)
                best = max(best, cur)
            return best

        single = kadane(arr)
        if k == 1:
            return single % (10 ** 9 + 7)
        total = sum(arr)
        prefix = cur = 0
        best_prefix = 0
        for x in arr:
            cur += x
            best_prefix = max(best_prefix, cur)
        cur = 0
        best_suffix = 0
        for x in reversed(arr):
            cur += x
            best_suffix = max(best_suffix, cur)
        spanning = best_suffix + best_prefix + max(0, total) * (k - 2)
        return max(single, kadane(arr * 2), spanning) % (10 ** 9 + 7)


if __name__ == "__main__":
    sol = Solution()
    assert sol.kConcatenationMaxSum([1, 2], 3) == 9
    assert sol.kConcatenationMaxSum([1, -2, 1], 5) == 2
    assert sol.kConcatenationMaxSum([-1, -2], 7) == 0
    print("OK")

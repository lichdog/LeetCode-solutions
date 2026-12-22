"""
Largest difference between successive elements in sorted order,
without sorting.
Approach: pigeonhole buckets of width (max-min)/(n-1); the maximum
gap cannot fall inside a bucket, so only neighbouring non-empty
buckets need comparing.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def maximumGap(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 2:
            return 0
        lo, hi = min(nums), max(nums)
        if lo == hi:
            return 0
        width = max(1, (hi - lo) // (n - 1))
        bucket_count = (hi - lo) // width + 1
        bucket_min = [None] * bucket_count
        bucket_max = [None] * bucket_count
        for x in nums:
            i = (x - lo) // width
            if bucket_min[i] is None or x < bucket_min[i]:
                bucket_min[i] = x
            if bucket_max[i] is None or x > bucket_max[i]:
                bucket_max[i] = x
        best = 0
        prev_max = None
        for i in range(bucket_count):
            if bucket_min[i] is None:
                continue
            if prev_max is not None:
                best = max(best, bucket_min[i] - prev_max)
            prev_max = bucket_max[i]
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maximumGap([3, 6, 9, 1]) == 3
    assert sol.maximumGap([10]) == 0
    print("OK")

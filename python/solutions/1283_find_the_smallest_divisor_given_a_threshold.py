"""
Find the smallest positive divisor such that summing ceil(num/divisor)
over the array is at most the threshold.
Approach: the sum decreases monotonically with the divisor, so binary
search the smallest divisor meeting the threshold.
Time: O(n log max). Space: O(1).
"""
from typing import List


class Solution:
    def smallestDivisor(self, nums: List[int], threshold: int) -> int:
        lo, hi = 1, max(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            total = sum((x + mid - 1) // mid for x in nums)
            if total <= threshold:
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    assert sol.smallestDivisor([1, 2, 5, 9], 6) == 5
    assert sol.smallestDivisor([2, 3, 5, 7, 11], 11) == 3
    assert sol.smallestDivisor([19], 5) == 4
    print("OK")

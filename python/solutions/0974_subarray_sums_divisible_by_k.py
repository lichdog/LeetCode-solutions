"""
Number of subarrays whose sum is divisible by k.
Approach: prefix sums modulo k; equal remainders bracket a divisible subarray.
Time: O(n). Space: O(k).
"""
from collections import Counter
from typing import List


class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        counts = Counter({0: 1})
        total = prefix = 0
        for x in nums:
            prefix = (prefix + x) % k
            total += counts[prefix]
            counts[prefix] += 1
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.subarraysDivByK([4, 5, 0, -2, -3, 1], 5) == 7
    assert sol.subarraysDivByK([5], 9) == 0
    print("OK")

"""
Summary: Count contiguous subarrays whose elements sum to k.
Approach: Prefix sums with a frequency map; each earlier prefix equal to
current minus k starts a valid subarray.
Time: O(n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        counts = Counter({0: 1})
        prefix = ans = 0
        for x in nums:
            prefix += x
            ans += counts[prefix - k]
            counts[prefix] += 1
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.subarraySum([1, 1, 1], 2) == 2
    assert s.subarraySum([1, 2, 3], 3) == 2
    print("OK")

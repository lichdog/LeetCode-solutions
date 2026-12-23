"""
Number of tuples (i, j, k, l) with nums1[i] + nums2[j] + nums3[k] + nums4[l]
equal to zero.
Approach: count all pair sums from the first two arrays, then match pair sums
from the last two against their negations.
Time: O(n^2). Space: O(n^2).
"""
from collections import Counter
from typing import List


class Solution:
    def fourSumCount(self, nums1: List[int], nums2: List[int],
                     nums3: List[int], nums4: List[int]) -> int:
        pair_sums = Counter(a + b for a in nums1 for b in nums2)
        return sum(pair_sums[-(c + d)] for c in nums3 for d in nums4)


if __name__ == "__main__":
    sol = Solution()
    assert sol.fourSumCount([1, 2], [-2, -1], [-1, 2], [0, 2]) == 2
    assert sol.fourSumCount([0], [0], [0], [0]) == 1
    print("OK")

"""
An array is good if some integer combination of its elements equals 1.
Approach: by Bezout's identity the set of achievable combinations is
exactly the multiples of the gcd of all elements, so check gcd == 1.
Time: O(n log max). Space: O(1).
"""
from functools import reduce
from math import gcd
from typing import List


class Solution:
    def isGoodArray(self, nums: List[int]) -> bool:
        return reduce(gcd, nums) == 1


if __name__ == "__main__":
    sol = Solution()
    assert sol.isGoodArray([12, 5, 7, 23]) is True
    assert sol.isGoodArray([29, 6, 10]) is True
    assert sol.isGoodArray([3, 6]) is False
    print("OK")

"""
Largest sum after negating exactly k elements (repeats allowed).
Approach: sort; flip negatives smallest-first, then spend leftover flips on the smallest absolute value.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def largestSumAfterKNegations(self, nums: List[int], k: int) -> int:
        a = sorted(nums)
        i = 0
        while k and i < len(a) and a[i] < 0:
            a[i] = -a[i]
            i += 1
            k -= 1
        if k % 2:
            a[a.index(min(a, key=abs))] *= -1
        return sum(a)


if __name__ == "__main__":
    sol = Solution()
    assert sol.largestSumAfterKNegations([4, 2, 3], 1) == 5
    assert sol.largestSumAfterKNegations([3, -1, 0, 2], 3) == 6
    assert sol.largestSumAfterKNegations([2, -3, -1, 5, -4], 2) == 13
    print("OK")

"""
Longest subarray where comparisons strictly alternate up/down.
Approach: sliding window tracking the last comparison sign; reset on equal neighbours.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        best = cur = 1
        prev = 0
        for a, b in zip(arr, arr[1:]):
            sign = (b > a) - (b < a)
            if sign == 0:
                cur = 1
            elif sign == -prev:
                cur += 1
            else:
                cur = 2
            prev = sign
            best = max(best, cur)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxTurbulenceSize([9, 4, 2, 10, 7, 8, 8, 1, 9]) == 5
    assert sol.maxTurbulenceSize([4, 8, 12, 16]) == 2
    assert sol.maxTurbulenceSize([100]) == 1
    print("OK")

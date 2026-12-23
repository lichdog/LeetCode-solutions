"""
In a sorted array, return the element occurring more than a quarter of
the time (guaranteed to exist).
Approach: such an element must occupy one of the quarter, half, or
three-quarter positions; test those candidates by binary-searching
their spans.
Time: O(log n). Space: O(1).
"""
from bisect import bisect_left, bisect_right
from typing import List


class Solution:
    def findSpecialInteger(self, arr: List[int]) -> int:
        n = len(arr)
        for idx in (n // 4, n // 2, 3 * n // 4):
            value = arr[idx]
            count = bisect_right(arr, value) - bisect_left(arr, value)
            if count * 4 > n:
                return value
        return arr[0]


if __name__ == "__main__":
    sol = Solution()
    assert sol.findSpecialInteger([1, 2, 2, 6, 6, 6, 6, 7, 10]) == 6
    assert sol.findSpecialInteger([1, 1]) == 1
    print("OK")

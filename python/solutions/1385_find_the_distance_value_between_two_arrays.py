"""
Count elements of arr1 with no element of arr2 within distance d.
Approach: sort arr2 and binary-search the nearest neighbour of each value.
Time: O((n + m) log m). Space: O(m).
"""
from bisect import bisect_left
from typing import List


class Solution:
    def findTheDistanceValue(self, arr1: List[int], arr2: List[int], d: int) -> int:
        arr2.sort()
        count = 0
        for x in arr1:
            i = bisect_left(arr2, x)
            near = [arr2[j] for j in (i - 1, i) if 0 <= j < len(arr2)]
            if all(abs(x - y) > d for y in near):
                count += 1
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.findTheDistanceValue([4, 5, 8], [10, 9, 1, 8], 2) == 2
    assert s.findTheDistanceValue([1, 4, 2, 3], [-4, -3, 6, 10, 20, 30], 3) == 2
    assert s.findTheDistanceValue([2, 1, 100, 3], [-5, -2, 10, -3, 7], 6) == 1
    print("OK")

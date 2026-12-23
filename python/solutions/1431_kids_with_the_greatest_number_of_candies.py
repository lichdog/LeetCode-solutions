"""
For each kid, whether giving them all the extra candies makes them tied
for the most.
Approach: compare each count plus extra against the maximum.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        top = max(candies)
        return [c + extraCandies >= top for c in candies]


if __name__ == "__main__":
    s = Solution()
    assert s.kidsWithCandies([2, 3, 5, 1, 3], 3) == [True, True, True, False, True]
    assert s.kidsWithCandies([4, 2, 1, 1, 2], 1) == [True, False, False, False, False]
    assert s.kidsWithCandies([12, 1, 12], 10) == [True, False, True]
    print("OK")

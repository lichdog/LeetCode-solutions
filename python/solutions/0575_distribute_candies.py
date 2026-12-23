"""
Summary: With n candies (n even) of various types, eating n/2 of them, how
many distinct types can be eaten at most.
Approach: Answer is the smaller of the number of distinct types and n/2.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def distributeCandies(self, candyType: List[int]) -> int:
        return min(len(set(candyType)), len(candyType) // 2)


if __name__ == "__main__":
    s = Solution()
    assert s.distributeCandies([1, 1, 2, 2, 3, 3]) == 3
    assert s.distributeCandies([1, 1, 2, 3]) == 2
    assert s.distributeCandies([6, 6, 6, 6]) == 1
    print("OK")

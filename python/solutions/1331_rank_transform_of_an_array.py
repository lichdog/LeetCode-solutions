"""
Replace each element by its rank among the distinct values, starting at 1.
Approach: sort the unique values and map each to its position.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        rank = {x: i + 1 for i, x in enumerate(sorted(set(arr)))}
        return [rank[x] for x in arr]


if __name__ == "__main__":
    s = Solution()
    assert s.arrayRankTransform([40, 10, 20, 30]) == [4, 1, 2, 3]
    assert s.arrayRankTransform([100, 100, 100]) == [1, 1, 1]
    assert s.arrayRankTransform([37, 12, 28, 9, 100, 56, 80, 5, 12]) == [5, 3, 4, 2, 8, 6, 7, 1, 3]
    print("OK")

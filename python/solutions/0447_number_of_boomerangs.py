"""
Ordered triples (i, j, k) with dist(i, j) == dist(i, k), j != k.
Approach: for each centre i, count other points by squared distance; a group
of c equal distances contributes c * (c - 1) triples.
Time: O(n^2). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def numberOfBoomerangs(self, points: List[List[int]]) -> int:
        total = 0
        for x1, y1 in points:
            counts = Counter((x1 - x2) ** 2 + (y1 - y2) ** 2
                             for x2, y2 in points)
            total += sum(c * (c - 1) for c in counts.values())
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.numberOfBoomerangs([[0, 0], [1, 0], [2, 0]]) == 2
    assert sol.numberOfBoomerangs([[1, 1], [2, 2], [3, 3]]) == 2
    assert sol.numberOfBoomerangs([[1, 1]]) == 0
    print("OK")

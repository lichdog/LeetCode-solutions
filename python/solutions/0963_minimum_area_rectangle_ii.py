"""
Smallest area of any (possibly tilted) rectangle with corners among the points.
Approach: group point pairs by diagonal midpoint and squared length; each pair of diagonals in a group forms a rectangle, area from side vectors.
Time: O(n^3) worst case over diagonal pairs. Space: O(n^2).
"""
from collections import defaultdict
from typing import List


class Solution:
    def minAreaFreeRect(self, points: List[List[int]]) -> float:
        groups = defaultdict(list)
        for i, (x1, y1) in enumerate(points):
            for x2, y2 in points[i + 1:]:
                key = (x1 + x2, y1 + y2, (x1 - x2) ** 2 + (y1 - y2) ** 2)
                groups[key].append((x1, y1, x2, y2))
        best = float('inf')
        for diags in groups.values():
            for i, (ax, ay, cx, cy) in enumerate(diags):
                for bx, by, _, _ in diags[i + 1:]:
                    area = abs((bx - ax) * (cy - ay) - (by - ay) * (cx - ax))
                    # cross product of adjacent sides AB and AC is the area directly
                    best = min(best, area)
        return best if best != float('inf') else 0.0


if __name__ == "__main__":
    sol = Solution()
    assert abs(sol.minAreaFreeRect([[1, 2], [2, 1], [1, 0], [0, 1]]) - 2.0) < 1e-9
    assert sol.minAreaFreeRect([[0, 1], [2, 1], [1, 1], [1, 0], [2, 0]]) == 1.0
    assert sol.minAreaFreeRect([[0, 3], [1, 2], [3, 1], [1, 3], [2, 1]]) == 0.0
    assert abs(sol.minAreaFreeRect([[3, 1], [1, 1], [0, 1], [2, 1], [3, 3], [3, 2], [0, 2], [2, 3]]) - 2.0) < 1e-9
    print("OK")

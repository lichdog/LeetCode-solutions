"""
Summary: Given points in the plane, find the largest number lying on one
straight line.
Approach: For each point as anchor, group the other points by normalised
direction (dx, dy reduced by gcd with a canonical sign) and track the
largest group plus the anchor.
Complexity: O(n^2) time, O(n) space.
"""
from math import gcd
from typing import List

class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        if n <= 2:
            return n
        best = 1
        for i in range(n):
            counts = {}
            x1, y1 = points[i]
            for j in range(n):
                if i == j:
                    continue
                dx = points[j][0] - x1
                dy = points[j][1] - y1
                g = gcd(dx, dy)
                dx //= g
                dy //= g
                if dx < 0 or (dx == 0 and dy < 0):
                    dx, dy = -dx, -dy
                counts[(dx, dy)] = counts.get((dx, dy), 0) + 1
            best = max(best, max(counts.values()) + 1)
        return best

if __name__ == "__main__":
    s = Solution()
    assert s.maxPoints([[1, 1], [2, 2], [3, 3]]) == 3
    assert s.maxPoints([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]) == 4
    print("OK")

"""
Summary: Points on the convex hull boundary of a set of trees, for a fence
enclosing them all.
Approach: Monotone chain: sort points, build lower and upper hulls keeping
collinear boundary points (pop only on a strict clockwise turn).
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def outerTrees(self, trees: List[List[int]]) -> List[List[int]]:
        points = sorted({tuple(p) for p in trees})
        if len(points) <= 1:
            return [list(p) for p in points]

        def cross(o, a, b):
            return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

        lower = []
        for p in points:
            while len(lower) >= 2 and cross(lower[-2], lower[-1], p) < 0:
                lower.pop()
            lower.append(p)
        upper = []
        for p in reversed(points):
            while len(upper) >= 2 and cross(upper[-2], upper[-1], p) < 0:
                upper.pop()
            upper.append(p)
        return [list(p) for p in set(lower + upper)]


if __name__ == "__main__":
    s = Solution()
    got = {tuple(p) for p in s.outerTrees(
        [[1, 1], [2, 2], [2, 0], [2, 4], [3, 3], [4, 2]])}
    assert got == {(1, 1), (2, 0), (4, 2), (3, 3), (2, 4)}
    got2 = {tuple(p) for p in s.outerTrees([[1, 2], [2, 2], [4, 2]])}
    assert got2 == {(1, 2), (2, 2), (4, 2)}
    print("OK")

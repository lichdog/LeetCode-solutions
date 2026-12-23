"""
Summary: Whether four points form a square.
Approach: The six pairwise squared distances of a square are four equal sides
and two equal diagonals twice as large; check that multiset pattern.
Time: O(1). Space: O(1).
"""
from typing import List


class Solution:
    def validSquare(self, p1: List[int], p2: List[int],
                    p3: List[int], p4: List[int]) -> bool:
        points = [p1, p2, p3, p4]
        dists = sorted(
            (points[i][0] - points[j][0]) ** 2
            + (points[i][1] - points[j][1]) ** 2
            for i in range(4) for j in range(i + 1, 4))
        return dists[0] > 0 and dists[:4] == [dists[0]] * 4 \
            and dists[4:] == [2 * dists[0]] * 2


if __name__ == "__main__":
    s = Solution()
    assert s.validSquare([0, 0], [1, 1], [1, 0], [0, 1]) is True
    assert s.validSquare([0, 0], [1, 1], [1, 0], [0, 12]) is False
    assert s.validSquare([1, 0], [-1, 0], [0, 1], [0, -1]) is True
    print("OK")

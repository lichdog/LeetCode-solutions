"""
Uniformly random integer point covered by a set of non-overlapping
rectangles, weighted by how many points each contains.
Approach: prefix-sum the point counts, pick a rectangle by a random rank,
then a uniform point inside it.
Time: O(n) setup, O(log n) per pick. Space: O(n).
"""
import random
from bisect import bisect_right
from typing import List


class Solution:
    def __init__(self, rects: List[List[int]]):
        self.rects = rects
        self.prefix = []
        total = 0
        for x1, y1, x2, y2 in rects:
            total += (x2 - x1 + 1) * (y2 - y1 + 1)
            self.prefix.append(total)

    def pick(self) -> List[int]:
        rank = random.randrange(self.prefix[-1])
        x1, y1, x2, y2 = self.rects[bisect_right(self.prefix, rank)]
        return [random.randint(x1, x2), random.randint(y1, y2)]


if __name__ == "__main__":
    sol = Solution([[1, 1, 5, 5]])
    for _ in range(100):
        x, y = sol.pick()
        assert 1 <= x <= 5 and 1 <= y <= 5
    print("OK")

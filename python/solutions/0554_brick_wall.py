"""
Summary: Draw a vertical line through a brick wall crossing as few bricks as
possible (edges do not count).
Approach: Count how many rows have a brick edge at each interior x position;
crossed bricks = rows minus the most common edge count.
Time: O(total bricks). Space: O(total bricks).
"""
from collections import Counter
from typing import List


class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        edges = Counter()
        for row in wall:
            x = 0
            for width in row[:-1]:
                x += width
                edges[x] += 1
        return len(wall) - (max(edges.values()) if edges else 0)


if __name__ == "__main__":
    s = Solution()
    assert s.leastBricks([[1, 2, 2, 1], [3, 1, 2], [1, 3, 2],
                          [2, 4], [3, 1, 2], [1, 3, 1, 1]]) == 2
    assert s.leastBricks([[1], [1], [1]]) == 3
    print("OK")

"""
Fewest vertical arrows so each balloon interval is hit by at least
one arrow shot at some x inside it.
Approach: greedy by earliest finishing balloon; shoot at its right
edge, skip every balloon that arrow also bursts, repeat.
Time: O(n log n). Space: O(1) besides sorting.
"""
from typing import List


class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        arrows = 0
        shot_x = None
        for start, end in sorted(points, key=lambda p: p[1]):
            if shot_x is None or start > shot_x:
                arrows += 1
                shot_x = end
        return arrows


if __name__ == "__main__":
    sol = Solution()
    assert sol.findMinArrowShots([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
    assert sol.findMinArrowShots([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4
    assert sol.findMinArrowShots([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2
    print("OK")

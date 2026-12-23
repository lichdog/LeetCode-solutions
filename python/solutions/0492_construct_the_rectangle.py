"""
Rectangle of the given area with length at least width and the smallest
possible difference between them.
Approach: search downward from sqrt(area) for the largest divisor to use as
the width.
Time: O(sqrt(area)). Space: O(1).
"""
from math import isqrt
from typing import List


class Solution:
    def constructRectangle(self, area: int) -> List[int]:
        for width in range(isqrt(area), 0, -1):
            if area % width == 0:
                return [area // width, width]
        return [area, 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.constructRectangle(4) == [2, 2]
    assert sol.constructRectangle(37) == [37, 1]
    assert sol.constructRectangle(122122) == [427, 286]
    print("OK")

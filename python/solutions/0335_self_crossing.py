"""
Whether a spiral path (up, left, down, right, ...) ever crosses itself.
Approach: only the last few segments can be hit, so check the three geometric crossing patterns against the previous five lengths.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def isSelfCrossing(self, distance: List[int]) -> bool:
        d = distance
        for i in range(3, len(d)):
            # Crosses the segment three steps back.
            if d[i] >= d[i - 2] and d[i - 1] <= d[i - 3]:
                return True
            # Meets the segment four steps back head-on.
            if i >= 4 and d[i - 1] == d[i - 3] \
                    and d[i] + d[i - 4] >= d[i - 2]:
                return True
            # Squeezes between the segments four and five steps back.
            if i >= 5 and d[i - 1] <= d[i - 3] \
                    and d[i - 2] >= d[i - 4] \
                    and d[i] + d[i - 4] >= d[i - 2] \
                    and d[i - 1] + d[i - 5] >= d[i - 3]:
                return True
        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.isSelfCrossing([2, 1, 1, 2]) is True
    assert sol.isSelfCrossing([1, 2, 3, 4]) is False
    assert sol.isSelfCrossing([1, 1, 1, 2, 1]) is True
    print("OK")

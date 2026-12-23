"""
Do two axis-aligned rectangles overlap with positive area?
Approach: they fail to overlap if one lies entirely left, right, above,
or below the other (touching edges do not count).
Time: O(1). Space: O(1).
"""
from typing import List


class Solution:
    def isRectangleOverlap(self, rec1: List[int], rec2: List[int]) -> bool:
        return not (rec1[2] <= rec2[0] or rec2[2] <= rec1[0] or
                    rec1[3] <= rec2[1] or rec2[3] <= rec1[1])


if __name__ == "__main__":
    s = Solution()
    assert s.isRectangleOverlap([0,0,2,2], [1,1,3,3]) is True
    assert s.isRectangleOverlap([0,0,1,1], [1,0,2,1]) is False
    assert s.isRectangleOverlap([0,0,1,1], [2,2,3,3]) is False
    print("OK")

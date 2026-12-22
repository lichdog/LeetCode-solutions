"""
Total area covered by two axis-aligned rectangles.
Approach: add both areas and subtract their overlap, if any.
Time: O(1). Space: O(1).
"""


class Solution:
    def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int,
                    bx1: int, by1: int, bx2: int, by2: int) -> int:
        area = (ax2 - ax1) * (ay2 - ay1) + (bx2 - bx1) * (by2 - by1)
        overlap_w = min(ax2, bx2) - max(ax1, bx1)
        overlap_h = min(ay2, by2) - max(ay1, by1)
        if overlap_w > 0 and overlap_h > 0:
            area -= overlap_w * overlap_h
        return area


if __name__ == "__main__":
    sol = Solution()
    assert sol.computeArea(-3, 0, 3, 4, 0, -1, 9, 2) == 45
    assert sol.computeArea(-2, -2, 2, 2, -2, -2, 2, 2) == 16
    print("OK")

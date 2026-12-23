"""
Walk a spiral from a starting cell, recording cells inside the grid in
visit order.
Approach: simulate the spiral with leg lengths 1,1,2,2,3,3,... turning
clockwise, collecting in-bounds cells.
Time: O(max(r,c)^2). Space: O(r*c).
"""
from typing import List


class Solution:
    def spiralMatrixIII(self, rows: int, cols: int, rStart: int,
                        cStart: int) -> List[List[int]]:
        ans = [[rStart, cStart]]
        dirs = [(0,1), (1,0), (0,-1), (-1,0)]
        r, c, d, leg = rStart, cStart, 0, 1
        while len(ans) < rows * cols:
            for _ in range(2):
                dr, dc = dirs[d]
                for _ in range(leg):
                    r += dr; c += dc
                    if 0 <= r < rows and 0 <= c < cols:
                        ans.append([r, c])
                d = (d + 1) % 4
            leg += 1
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.spiralMatrixIII(1, 4, 0, 0) == [[0,0],[0,1],[0,2],[0,3]]
    assert s.spiralMatrixIII(5, 6, 1, 4) == [
        [1,4],[1,5],[2,5],[2,4],[2,3],[1,3],[0,3],[0,4],[0,5],[3,5],
        [3,4],[3,3],[3,2],[2,2],[1,2],[0,2],[4,5],[4,4],[4,3],[4,2],
        [4,1],[3,1],[2,1],[1,1],[0,1],[4,0],[3,0],[2,0],[1,0],[0,0]]
    print("OK")

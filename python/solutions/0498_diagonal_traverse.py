"""
Traverse a matrix along anti-diagonals, alternating direction each diagonal.
Approach: walk cell by cell with a direction vector, turning at the borders
whenever the next step would leave the matrix.
Time: O(mn). Space: O(1) besides the output.
"""
from typing import List


class Solution:
    def findDiagonalOrder(self, mat: List[List[int]]) -> List[int]:
        rows, cols = len(mat), len(mat[0])
        out = []
        r = c = 0
        dr, dc = -1, 1  # start heading up-right
        for _ in range(rows * cols):
            out.append(mat[r][c])
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols):
                if dr == -1:  # hit top or right edge: step right or down
                    if c + 1 < cols:
                        nc, nr = c + 1, r
                    else:
                        nr, nc = r + 1, c
                else:  # hit bottom or left edge: step down or right
                    if r + 1 < rows:
                        nr, nc = r + 1, c
                    else:
                        nr, nc = r, c + 1
                dr, dc = -dr, -dc
            r, c = nr, nc
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sol.findDiagonalOrder(
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 4, 7, 5, 3, 6, 8, 9]
    assert sol.findDiagonalOrder([[1, 2], [3, 4]]) == [1, 2, 3, 4]
    print("OK")

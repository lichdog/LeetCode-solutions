"""
Recolor the border of the connected same-coloured component containing (row, col); border cells touch a different colour or the grid edge.
Approach: flood fill the component, collect border cells, then recolor.
Time: O(rows * cols). Space: O(rows * cols).
"""
from typing import List


class Solution:
    def colorBorder(self, grid: List[List[int]], row: int, col: int, color: int) -> List[List[int]]:
        rows, cols = len(grid), len(grid[0])
        original = grid[row][col]
        seen = set()
        stack = [(row, col)]
        border = []
        while stack:
            r, c = stack.pop()
            if (r, c) in seen:
                continue
            seen.add((r, c))
            is_border = False
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc] != original:
                    is_border = True
                elif (nr, nc) not in seen:
                    stack.append((nr, nc))
            if is_border:
                border.append((r, c))
        for r, c in border:
            grid[r][c] = color
        return grid


if __name__ == "__main__":
    sol = Solution()
    assert sol.colorBorder([[1, 1], [1, 2]], 0, 0, 3) == [[3, 3], [3, 2]]
    assert sol.colorBorder([[1, 2, 2], [2, 3, 2]], 0, 1, 3) == [[1, 3, 3], [2, 3, 3]]
    assert sol.colorBorder([[1, 1, 1], [1, 1, 1], [1, 1, 1]], 1, 1, 2) == [[2, 2, 2], [2, 1, 2], [2, 2, 2]]
    print("OK")
